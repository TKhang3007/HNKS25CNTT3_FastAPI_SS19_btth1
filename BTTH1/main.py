from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from schemas import WarehouseCreate, WarehouseDetailResponse, PackageUpdate, WaybillResponse
from service import create_warehouse, get_warehouse_detail, update_package, delete_waybill

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/warehouses",status_code=status.HTTP_201_CREATED)
def create(warehouse: WarehouseCreate, db: Session = Depends(get_db)):
    return create_warehouse(warehouse, db)

@app.get("/warehouses/{warehouse_id}", response_model= WarehouseDetailResponse)
def detail(warehouse_id: int, db: Session = Depends(get_db)):
    return get_warehouse_detail(warehouse_id, db)

@app.patch("/packages/{package_id}")
def update(package_id: int, package: PackageUpdate, db: Session = Depends(get_db)):
    return update_package(package_id, package, db)

@app.delete("/waybills/{waybill_id}")
def delete(waybill_id: int, db: Session = Depends(get_db)):
    return delete_waybill(waybill_id, db)