from fastapi import HTTPException, status
from sqlalchemy.orm import Session, joinedload
from models import WarehouseModel, PackageModel, WaybillModel
from schemas import WarehouseCreate, PackageUpdate

def create_warehouse(warehouse: WarehouseCreate, db: Session):
    try:
        new_warehouse = WarehouseModel(**warehouse.model_dump())
        db.add(new_warehouse)
        db.commit()
        db.refresh(new_warehouse)
        return new_warehouse
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Lỗi hệ thống")

def get_warehouse_detail(id: int, db: Session):
    warehouse = db.query(WarehouseModel).options(joinedload(WarehouseModel.packages)).filter(WarehouseModel.id == id).first()
    if not warehouse:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="Warehouse not found")
    return warehouse


def update_package(id: int, package: PackageUpdate, db: Session):
    package_db = db.query(PackageModel).filter(PackageModel.id == id).first()
    if not package_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Package not found")
    try:
        update_data = package.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(package_db, key, value)
        db.commit()
        db.refresh(package_db)
        return package_db
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi hệ thống")

def delete_waybill(id: int, db: Session):
    waybill = db.query(WaybillModel).filter(WaybillModel.id == id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")
    try:
        db.delete(waybill)
        db.commit()
        return {
            "message": "Delete successful"
        }
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi hệ thống")