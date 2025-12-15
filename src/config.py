from dataclasses import dataclass
import os
from donenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    base_url: str = os.getenv("BASE_URL").rstrip("/")
    timeout: int = int(os.getenv("TIMEOUT"))
