from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query, status 
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.backend.database import get_db
from app.backend.models import Formula1Drivers
from app.backend.schemas import DriverCreate, DriverResponse, DriverUpdate


router = APIRouter(prefix="/drivers", tags=["drivers"])

NOT_FOUND_DETAIL = "Driver not found"
CONFLICT_DETAIL = "Driver already exists"

NOT_FOUND: dict[int | str, dict[str, Any]] = {404: {"description": NOT_FOUND_DETAIL}}
CONFLICT: dict[int | str, dict[str, Any]] = {409: {"description": CONFLICT_DETAIL}}


def get_driver_or_404(driver_id: int, db: Session) -> Formula1Drivers:
    driver = db.query(Formula1Drivers).filter(Formula1Drivers.id == driver_id).first()
    if driver is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=NOT_FOUND_DETAIL)
    return driver

def check_for_duplicate(name: str, db: Session, ignore_id: int | None = None) -> None:
    query = db.query(Formula1Drivers).filter(
        func.lower(Formula1Drivers.name) == name.lower()
    )
    if ignore_id is not None: 
        query = query.filter(Formula1Drivers.id != ignore_id)
    if query.first() is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=CONFLICT_DETAIL)

@router.get("/", response_model=list[DriverResponse])
def read_drivers(
    name: str | None = Query(None, description="Filter F1 Drivers"),
    db: Session = Depends(get_db)
):
    query = db.query(Formula1Drivers)
    if name: 
        query = query.filter(Formula1Drivers.name.ilike(f"%{name}%"))
    return query.order_by(Formula1Drivers.id).all()

@router.get("/{driver_id}", response_model=DriverResponse, responses=NOT_FOUND)
def read_driver_id(driver_id: int, db:Session = Depends(get_db)):
    return get_driver_or_404(driver_id, db)

@router.post("/", response_model=DriverResponse, status_code=status.HTTP_201_CREATED, responses=CONFLICT)
def create_driver(driver: DriverCreate, db:Session = Depends(get_db)):
    check_for_duplicate(driver.name, db)
    db_driver = Formula1Drivers(**driver.model_dump())
    db.add(db_driver)
    db.commit()
    db.refresh(db_driver)
    return db_driver

@router.put("/{driver_id}", response_model=DriverResponse, responses={**NOT_FOUND, **CONFLICT})
def update_driver(driver_id: int, driver: DriverUpdate, db:Session = Depends(get_db)):
    db_driver = get_driver_or_404(driver_id, db)
    check_for_duplicate(driver.name, db, ignore_id=driver_id)
    for field, value in driver.model_dump().items():
        setattr(db_driver, field, value)
    db.commit()
    db.refresh(db_driver)
    return db_driver

@router.delete("/{driver_id}", status_code=status.HTTP_204_NO_CONTENT, responses=NOT_FOUND)
def delete_driver(driver_id: int, db: Session = Depends(get_db)):
    db_driver = get_driver_or_404(driver_id, db)
    db.delete(db_driver)
    db.commit()