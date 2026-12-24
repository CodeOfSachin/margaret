from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_DIR = BACKEND_DIR.parent
load_dotenv(BACKEND_DIR / ".env")

def _as_bool(value: str | None, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-6.3-astra").strip()
SAFETY_MODEL = os.getenv("SAFETY_MODEL", OPENAI_MODEL).strip()
SAFETY_AI_CHECK = _as_bool(os.getenv("SAFETY_AI_CHECK"), True)
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", str(BACKEND_DIR / "margaret.db"))).expanduser()
MAX_HISTORY_MESSAGES = max(8, int(os.getenv("MAX_HISTORY_MESSAGES", "24")))
MAX_MESSAGE_CHARS = max(200, int(os.getenv("MAX_MESSAGE_CHARS", "2000")))
CORS_ORIGINS = [item.strip() for item in os.getenv("CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000").split(",") if item.strip()]