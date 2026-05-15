from dataclasses import dataclass


@dataclass
class Settings:
    reduced: bool = False
    volume: int = 60
    muted: bool = False

def read_settings(path):
    from .storage import read_data

    data = read_data(path).get("settings")
    if not isinstance(data, dict):
        return Settings()
    volume = data.get("volume")
    return Settings(data.get("reduced") is True,
                    max(0, min(100, volume)) if type(volume) is int else 60,
                    data.get("muted") is True)


def save_settings(path, settings):
    from .storage import read_data, write_data

    data = read_data(path)
    data["settings"] = vars(settings)
    try:
        write_data(path, data)
    except OSError:
        pass
