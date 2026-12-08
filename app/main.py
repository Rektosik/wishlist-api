from collections.abc import Iterator

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.cache import check_redis_connection
from app.config import get_allowed_origins
from app.db import SessionLocal, check_db_connection
from app.models import Item

app = FastAPI(title="Wishlist API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_methods=["*"],
    allow_headers=["*"],
)


class ItemIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    price: float | None = None


class ItemOut(ItemIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health")
def health() -> dict[str, str]:
    try:
        check_db_connection()
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Database unavailable") from exc
    try:
        check_redis_connection()
        redis_state = "ok"
    except Exception:
        redis_state = "unavailable"
    return {"status": "ok", "redis": redis_state}


@app.get("/items", response_model=list[ItemOut])
def list_items(db: Session = Depends(get_db)) -> list[Item]:
    return db.query(Item).order_by(Item.id).all()


@app.post("/items", response_model=ItemOut, status_code=201)
def create_item(item: ItemIn, db: Session = Depends(get_db)) -> Item:
    created = Item(title=item.title, price=item.price)
    db.add(created)
    db.commit()
    db.refresh(created)
    return created


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)) -> Response:
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return Response(status_code=204)
