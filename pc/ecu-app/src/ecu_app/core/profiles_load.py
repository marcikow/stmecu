import json
from pathlib import Path

def find_profiles_path():
    for parent in Path(__file__).resolve().parents:
        candidate = parent / "calibration" / "profiles.json"
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("profiles.json not found")


def load_profiles():
    path = find_profiles_path()
    with open(path, 'r') as f:
        return json.load(f)