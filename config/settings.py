import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

def get_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Environment variable {name} not set")
    return value

SAUSEDEMO_USERNAME=os.getenv("SAUSEDEMO_USERNAME")
SAUSEDEMO_PASSWORD=os.getenv("SAUSEDEMO_PASSWORD")