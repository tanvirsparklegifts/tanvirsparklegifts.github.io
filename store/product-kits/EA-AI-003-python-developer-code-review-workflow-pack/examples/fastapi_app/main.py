from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="EA Demo API", version="1.0.0")

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(ge=1, le=1000)

class Item(BaseModel):
    id: int
    name: str
    quantity: int

# Demo-only in-memory storage; data resets when the process restarts.
_items: dict[int, Item] = {}
_next_id = 1

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate) -> Item:
    global _next_id
    item = Item(id=_next_id, name=payload.name, quantity=payload.quantity)
    _items[_next_id] = item
    _next_id += 1
    return item

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    item = _items.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
