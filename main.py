from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from schemas import InventoryCreate
from user_service import create_inventory

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/inventories")
def create(
    inventory: InventoryCreate,
    db: Session = Depends(get_db)
):
    return create_inventory(db, inventory)