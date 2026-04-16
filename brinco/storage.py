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
    write_data(path, {"distance": result.distance, "shards": result.shards})
