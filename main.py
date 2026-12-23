from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel
from database import engine, get_session

class Itemcreate(SQLModel):
    name: str
    description: str

class Item(Itemcreate, table=True):
    id: int | None = Field(default=None, primary_key=True)

@asynccontextmanager
async def lifespan(app):
    SQLModel.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/items/", response_model=Item, status_code=201)
def create_item(item: Itemcreate, session: Session = Depends(get_session)):
    item = Item.model_validate(item)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int, session: Session = Depends(get_session)):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
