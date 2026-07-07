from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import InventoryModel
from schemas import InventoryCreate


def create_inventory(db: Session, inventory: InventoryCreate):
    existed = db.query(InventoryModel).filter(
        InventoryModel.warehouse_code == inventory.warehouse_code
    ).first()

    if existed:
        raise HTTPException(
            status_code=400,
            detail="Mã kho vận đã tồn tại trên hệ thống, không thể tạo trùng"
        )

    new_inventory = InventoryModel(
        warehouse_code=inventory.warehouse_code,
        location=inventory.location
    )

    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return {
        "message": "Tạo kho vận thành công",
        "data": {
            "id": new_inventory.id,
            "warehouse_code": new_inventory.warehouse_code,
            "location": new_inventory.location
        }
    }