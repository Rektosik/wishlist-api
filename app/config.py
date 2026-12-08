import os


def _require(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Змінна середовища {name} не задана")
    return value


def get_database_url() -> str:
    return _require("DATABASE_URL")


def get_redis_url() -> str:
    return _require("REDIS_URL")


def get_allowed_origins() -> list[str]:
    raw = os.getenv("ALLOWED_ORIGINS", "")
    return [origin.strip() for origin in raw.split(",") if origin.strip()]
