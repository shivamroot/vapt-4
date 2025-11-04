from pydantic import BaseSettings


class Settings(BaseSettings):
DATABASE_URL: str = "sqlite+aiosqlite:///./vaptdb.sqlite"
REDIS_URL: str = "redis://localhost:6379/0"
SCAN_OUTPUT_DIR: str = "./outputs"
SAFE_MODE: bool = True # default non-destructive
CONCURRENCY: int = 10
FFUF_WORDLIST: str = "/usr/share/wordlists/dirb/common.txt"
ZAP_API_URL: str = "http://localhost:8080"
ZAP_API_KEY: str = ""


class Config:
env_file = ".env"


settings = Settings()