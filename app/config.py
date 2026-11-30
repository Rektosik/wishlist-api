import os


def get_database_url() -> str:
    return os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres:postgres@localhost:5432/wishlist",
    )


def get_redis_url() -> str:
    return os.getenv(
        "REDIS_URL",
        "redis://localhost:6379/0",
    )
