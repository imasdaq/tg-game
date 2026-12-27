"""Классы, предметы, награды и задания RPG."""

# Базовые параметры классов
CLASS_STATS = {
    "⚔️ Воин": {"hp": 110, "attack": 7, "defense": 4, "ability": "Мощный удар", "color": "🛡️"},
    "🧙 Маг": {"hp": 95, "attack": 9, "defense": 2, "ability": "Огненная вспышка", "color": "🔮"},
    "🕵️ Вор": {"hp": 100, "attack": 7, "defense": 3, "ability": "Теневая атака", "color": "🗡️"},
}

# Расширенный магазин
SHOP_ITEMS = {
    "Малое зелье лечения": {
        "price": 15,
        "type": "consumable",
        "effect": {"heal": 35},
        "emoji": "🧪",
    },
    "Большое зелье лечения": {
        "price": 35,
        "type": "consumable",
        "effect": {"heal": 70},
        "emoji": "🔮",
    },
    "Руна силы": {"price": 30, "type": "consumable", "effect": {"attack_plus": 1}, "emoji": "⚡"},
    "Кожаная броня": {
        "price": 30,
        "type": "consumable",
        "effect": {"defense_plus": 1},
        "emoji": "🛡️",
    },
    "Эликсир удачи": {"price": 50, "type": "consumable", "effect": {"luck_plus": 1}, "emoji": "🍀"},
    "Свиток телепортации": {
        "price": 25,
        "type": "consumable",
        "effect": {"escape": True},
        "emoji": "📜",
    },
    "Амулет защиты": {
        "price": 100,
        "type": "equipment",
        "effect": {"defense_plus": 2},
        "emoji": "🔮",
    },
    "Меч дракона": {"price": 200, "type": "equipment", "effect": {"attack_plus": 3}, "emoji": "⚔️"},
    # Питомцы в магазине
    "🐱 Кот": {"price": 150, "type": "pet", "pet_id": "cat", "emoji": "🐱"},
    "🐰 Кролик": {"price": 200, "type": "pet", "pet_id": "rabbit", "emoji": "🐰"},
    "🦉 Сова": {"price": 300, "type": "pet", "pet_id": "owl", "emoji": "🦉"},
    "🐺 Волк": {"price": 400, "type": "pet", "pet_id": "wolf", "emoji": "🐺"},
    "🦅 Феникс": {"price": 800, "type": "pet", "pet_id": "phoenix", "emoji": "🦅"},
    "🐉 Дракон": {"price": 1000, "type": "pet", "pet_id": "dragon", "emoji": "🐉"},
}

# Система достижений
ACHIEVEMENTS = {
    "first_blood": {
        "name": "🩸 Первая кровь",
        "desc": "Победите первого врага",
        "reward": {"gold": 20, "xp": 50},
    },
    "rich_player": {
        "name": "💰 Богач",
        "desc": "Накопите 1000 золота",
        "reward": {"gold": 200, "xp": 300},
    },
    "level_master": {
        "name": "⭐ Мастер уровней",
        "desc": "Достигните 10 уровня",
        "reward": {"gold": 500, "xp": 1000},
    },
    "quest_hunter": {
        "name": "📜 Охотник за квестами",
        "desc": "Выполните 10 квестов",
        "reward": {"gold": 300, "xp": 400},
    },
    "pvp_champion": {
        "name": "🏆 Чемпион PvP",
        "desc": "Победите 20 игроков",
        "reward": {"gold": 400, "xp": 500},
    },
    "pet_lover": {
        "name": "🐾 Любитель питомцев",
        "desc": "Получите 3 питомца",
        "reward": {"gold": 150, "xp": 200},
    },
    "clan_leader": {
        "name": "🏰 Лидер клана",
        "desc": "Создайте клан",
        "reward": {"gold": 250, "xp": 300},
    },
    "business_tycoon": {
        "name": "🏢 Бизнес-магнат",
        "desc": "Владейте 3 бизнесами",
        "reward": {"gold": 300, "xp": 400},
    },
    "daily_master": {
        "name": "📅 Мастер ежедневных",
        "desc": "Получите 7 ежедневных наград подряд",
        "reward": {"gold": 400, "xp": 600},
    },
    "inventory_collector": {
        "name": "🎒 Коллекционер",
        "desc": "Соберите 10 разных предметов",
        "reward": {"gold": 200, "xp": 300},
    },
}

# Система питомцев
PETS = {
    "dragon": {
        "name": "🐉 Дракон",
        "bonus": {"attack": 5, "defense": 3},
        "rarity": "legendary",
        "emoji": "🐉",
    },
    "phoenix": {
        "name": "🦅 Феникс",
        "bonus": {"hp": 50, "heal": 10},
        "rarity": "legendary",
        "emoji": "🦅",
    },
    "wolf": {
        "name": "🐺 Волк",
        "bonus": {"attack": 3, "speed": 2},
        "rarity": "rare",
        "emoji": "🐺",
    },
    "cat": {"name": "🐱 Кот", "bonus": {"luck": 2, "gold": 5}, "rarity": "common", "emoji": "🐱"},
    "owl": {"name": "🦉 Сова", "bonus": {"xp": 10, "wisdom": 1}, "rarity": "rare", "emoji": "🦉"},
    "rabbit": {
        "name": "🐰 Кролик",
        "bonus": {"speed": 3, "escape": 1},
        "rarity": "common",
        "emoji": "🐰",
    },
}

# Бизнесы
BUSINESSES = {
    "stall": {"name": "🧺 Ларёк", "price": 50, "income_per_min": 2},
    "shop": {"name": "🏪 Магазин", "price": 800, "income_per_min": 6},
    "farm": {"name": "🌾 Ферма", "price": 1500, "income_per_min": 12},
    "mine": {"name": "⛏️ Шахта", "price": 3000, "income_per_min": 25},
}

# Ежедневные награды
DAILY_REWARDS = {
    1: {"gold": 10, "xp": 20, "item": "Малое зелье лечения"},
    2: {"gold": 15, "xp": 25, "item": "Руна силы"},
    3: {"gold": 20, "xp": 30, "item": "Кожаная броня"},
    4: {"gold": 25, "xp": 35, "item": "Малое зелье лечения"},
    5: {"gold": 30, "xp": 40, "item": "Эликсир удачи"},
    6: {"gold": 35, "xp": 45, "item": "Свиток телепортации"},
    7: {"gold": 50, "xp": 60, "item": "Большое зелье лечения"},
}

# Система квестов
QUESTS = {
    "rat_hunter": {
        "title": "Крысолов",
        "desc": "Убей 3 крыс в окрестностях.",
        "target_type": "rat",
        "required": 3,
        "reward": {"xp": 100, "gold": 30, "item": "Малое зелье лечения"},
    },
    "goblin_slayer": {
        "title": "Истребитель гоблинов",
        "desc": "Победите 5 гоблинов.",
        "target_type": "goblin",
        "required": 5,
        "reward": {"xp": 150, "gold": 50, "item": "Руна силы"},
    },
    "wolf_hunter": {
        "title": "Охотник на волков",
        "desc": "Убейте 4 волка.",
        "target_type": "wolf",
        "required": 4,
        "reward": {"xp": 200, "gold": 75, "item": "Кожаная броня"},
    },
    "business_owner": {
        "title": "Владелец бизнеса",
        "desc": "Купите 2 бизнеса.",
        "target_type": "businesses_owned",
        "required": 2,
        "reward": {"xp": 180, "gold": 150, "item": "Амулет защиты"},
    },
}
