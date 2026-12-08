import redis

from app.config import get_redis_url


def check_redis_connection() -> bool:
    client = redis.Redis.from_url(
        get_redis_url(), socket_connect_timeout=3, socket_timeout=3
    )
    try:
        return bool(client.ping())
    finally:
        client.close()
