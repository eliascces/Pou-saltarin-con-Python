from dataclasses import dataclass
import json
from pathlib import Path
import os
import tempfile


@dataclass(frozen=True, order=True)
class Record:
    distance: int = 0
    shards: int = 0


def data_path():
    home = Path(os.environ.get("LOCALAPPDATA") or Path.home() / ".local" / "share")
    return home / "Brinco Mineral" / "progreso.json"


def write_data(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    name = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as entry:
            name = entry.name
            json.dump(data, entry, ensure_ascii=False)
        os.replace(name, path)
    finally:
        if name is not None:
            Path(name).unlink(missing_ok=True)


def save_record(path, result):
    data = read_data(path)
    data.update(distance=result.distance, shards=result.shards)
    write_data(path, data)

def read_data(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError):
        return {}
    return value if isinstance(value, dict) else {}


def read_record(path):
    data = read_data(path)
    values = data.get("distance", 0), data.get("shards", 0)
    if any(type(value) is not int or value < 0 for value in values):
        return Record()
    return Record(*values)


def update_record(path, score):
    prior = read_record(path)
    result = Record(*score)
    if result <= prior:
        return prior, False
    try:
        save_record(path, result)
    except OSError:
        return result, True
    return result, True
