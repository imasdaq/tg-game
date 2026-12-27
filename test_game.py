"""Проверки без сети, настоящего токена и пользовательских сохранений."""

import os
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from telegram.ext import CommandHandler

import gamecode_ru as game
from storage import load_records, save_records


class StorageTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "game_data.json"

    def test_missing_and_round_trip(self):
        self.assertEqual(load_records(self.path), {})
        data = {"1": {"name": "Алёна", "gold": 17}}
        save_records(self.path, data)
        self.assertEqual(load_records(self.path), data)

    def test_invalid_save_is_not_overwritten(self):
        for raw in (b"{", b"[]", b'{"1": null}', b"\xff"):
            with self.subTest(raw=raw), patch.object(game, "DATA_FILE", self.path):
                self.path.write_bytes(raw)
                with self.assertRaises(ValueError):
                    game.load_players()
                self.assertEqual(self.path.read_bytes(), raw)

    def test_failed_write_leaves_previous_data_and_no_temp_files(self):
        original = {"1": {"level": 10}}
        save_records(self.path, original)
        with self.assertRaises(TypeError):
            save_records(self.path, {"1": {"invalid": object()}})
        with (
            patch.object(Path, "replace", side_effect=PermissionError),
            self.assertRaises(PermissionError),
        ):
            save_records(self.path, {})
        self.assertEqual(load_records(self.path), original)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_legacy_players_keep_progress(self):
        original = {"1": {"gold": 123, "pets": ["wolf"]}, "2": {"gold": 2}}
        save_records(self.path, original)
        with patch.multiple(game, DATA_FILE=self.path, players={}):
            game.load_players()
            self.assertEqual(game.players["1"]["gold"], 123)
            self.assertEqual(game.players["1"]["pets"], ["wolf"])
            game.players["1"]["businesses"]["test"] = {}
            self.assertEqual(game.players["2"]["businesses"], {})
            self.assertEqual(load_records(self.path), original)


class GameTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        state = patch.multiple(
            game,
            players={},
            clans={},
            DATA_FILE=root / "players.json",
            CLANS_FILE=root / "clans.json",
        )
        state.start()
        self.addCleanup(state.stop)
        self.user = SimpleNamespace(id=7, first_name="A <B> & C")
        self.update = SimpleNamespace(
            effective_user=self.user,
            message=AsyncMock(),
            callback_query=None,
            effective_chat=SimpleNamespace(id=7),
        )
        self.context = SimpleNamespace(user_data={}, args=[])
        self.player = game.ensure_player(7, self.user.first_name)

    async def test_start_and_class_selection(self):
        await game.start(self.update, self.context)
        self.assertIn("A &lt;B&gt; &amp; C", self.update.message.reply_text.call_args.args[0])
        self.update.message.text = "⚔️ Воин"
        await game.text_router(self.update, self.context)
        self.assertEqual(self.player["class"], "⚔️ Воин")
        self.assertIn("rat_hunter", self.player["quests"])
        self.assertEqual(self.context.user_data["state"], "idle")

    async def test_menu(self):
        game.set_class(self.player, "🧙 Маг")
        for row in game.MAIN_KB.keyboard:
            for button in row:
                with (
                    self.subTest(button=button.text),
                    patch.object(game.random, "choice", return_value="gold"),
                ):
                    self.update.message.text = button.text
                    self.update.message.reply_text.reset_mock()
                    await game.text_router(self.update, self.context)
                    self.update.message.reply_text.assert_awaited()
                    self.assertNotIn("Не понимаю", self.update.message.reply_text.call_args.args[0])

    def test_daily_cooldown_and_missed_day(self):
        self.player["xp"] = 99
        self.assertTrue(game.claim_daily_reward(self.player)["success"])
        self.assertEqual(self.player["level"], 2)
        self.assertFalse(game.claim_daily_reward(self.player)["success"])
        self.player["last_daily_reward"] = (datetime.now() - timedelta(days=3)).isoformat()
        self.assertEqual(game.claim_daily_reward(self.player)["streak"], 1)

    async def test_adventure_credits_items_and_gold_once(self):
        for event, target in (("item", "items_found"), ("gold", "gold_earned")):
            self.player["quests"][target] = {
                "status": "active",
                "target_type": target,
                "progress": 0,
                "required": 1,
                "reward": {"xp": 5, "gold": 3},
            }
            self.context.user_data.clear()
            with patch.object(game.random, "choice", side_effect=[event, "Руна силы"]):
                await game.adventure_cmd(self.update, self.context)
            self.assertEqual(self.player["quests"][target]["status"], "completed")
            self.assertEqual(game.update_quests(self.player, **{target: 1}), "")
        self.assertEqual(self.player["xp"], 10)
        self.assertNotIn("first_blood", self.player["achievements"])

    async def test_battle_rejects_old_buttons_and_credits_victory_once(self):
        game.set_class(self.player, "⚔️ Воин")
        enemy = {"name": "Крыса", "type": "rat", "hp": 1, "defense": 1, "gold": 8, "xp": 25}
        self.context.user_data["battle"] = {"chat_id": 7, "message_id": 3, "enemy": enemy}
        query = AsyncMock()
        query.from_user = self.user
        query.data = "battle:attack"
        query.message = SimpleNamespace(chat_id=7, message_id=2)
        self.update.callback_query = query
        await game.battle_callback(self.update, self.context)
        self.assertEqual(enemy["hp"], 1)
        query.message.message_id = 3
        await game.battle_callback(self.update, self.context)
        await game.battle_callback(self.update, self.context)
        self.assertEqual(self.player["quests"]["rat_hunter"]["progress"], 1)
        self.assertEqual(self.player["gold"], 50 + 8 + 20)
        self.assertIn("first_blood", self.player["achievements"])

    def test_clan_and_player_round_trip(self):
        self.assertTrue(game.create_clan("Тест", "7", self.player["name"]))
        game.load_clans()
        game.load_players()
        self.assertEqual(game.clans["Тест"]["members"], ["7"])
        self.assertEqual(game.players["7"]["clan"], "Тест")

    def test_startup_requires_token(self):
        with (
            patch.dict(os.environ, {"BOT_TOKEN": " "}),
            self.assertRaisesRegex(SystemExit, "BOT_TOKEN"),
        ):
            game.main()

    def test_application_builds_offline(self):
        app = game.build_application("123:test")
        commands = {
            name
            for handler in app.handlers[0]
            if isinstance(handler, CommandHandler)
            for name in handler.commands
        }
        self.assertTrue({"start", "quests", "pvp", "adventure"} <= commands)
