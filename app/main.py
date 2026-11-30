from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.cache import check_redis_connection
from app.db import check_db_connection

app = FastAPI(title="Wishlist API")


class WishlistItemIn(BaseModel):
    title: str
    price: float | None = None


class WishlistItemOut(WishlistItemIn):
    id: int


_ITEMS: list[WishlistItemOut] = []
_NEXT_ID = 1


@app.get("/health")
def health() -> dict[str, str]:
    try:
        check_db_connection()
        check_redis_connection()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Dependency error: {exc}") from exc
    return {"status": "ok"}


@app.get("/items", response_model=list[WishlistItemOut])
def list_items() -> list[WishlistItemOut]:
    return _ITEMS


@app.post("/items", response_model=WishlistItemOut, status_code=201)
def create_item(item: WishlistItemIn) -> WishlistItemOut:
    global _NEXT_ID
    created = WishlistItemOut(id=_NEXT_ID, title=item.title, price=item.price)
    _NEXT_ID += 1
    _ITEMS.append(created)
    return created
