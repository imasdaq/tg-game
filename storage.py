"""Хранение игроков и кланов в локальных JSON-файлах."""

import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile


def load_records(filename: str | Path) -> dict[str, dict]:
    path = Path(filename)
    try:
        with path.open(encoding="utf-8") as stream:
            records = json.load(stream)
    except FileNotFoundError:
        return {}
    except ValueError as exc:
        raise ValueError(f"Не удалось прочитать {path}. Проверьте JSON и кодировку UTF-8.") from exc
    if not isinstance(records, dict) or not all(isinstance(v, dict) for v in records.values()):
        raise ValueError(f"В {path} ожидается словарь записей.")
    return records


def save_records(filename: str | Path, records: dict[str, dict]) -> None:
    """Подменяем файл только после успешной записи в том же каталоге."""
    path = Path(filename)
    temp = None
    try:
        with NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as stream:
            temp = Path(stream.name)
            json.dump(records, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.flush()
            os.fsync(stream.fileno())
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
