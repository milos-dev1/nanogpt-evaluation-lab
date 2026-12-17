"""Read configuration from environment variables and an optional .env file."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    api_key: str = os.getenv("NANOGPT_API_KEY", "")
    base_url: str = os.getenv("NANOGPT_BASE_URL", "https://nano-gpt.com/api/v1").rstrip("/")
    model: str = os.getenv("NANOGPT_MODEL", "chatgpt-4o-latest")
    dataset_path: Path = Path(os.getenv("DATASET_PATH", "data/questions.json"))
    report_dir: Path = Path(os.getenv("REPORT_DIR", "reports"))

settings = Settings()
