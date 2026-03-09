from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.vehiculo import Vehiculo
from app.schemas.vehiculo import VehiculoCreate

router = APIRouter()

@router.get("/vehiculos")
def get_vehiculos(db: Session = Depends(get_db)):
    return db.query(Vehiculo).all()

@router.post("/vehiculos")
def create_vehiculo(vehiculo: VehiculoCreate, db: Session = Depends(get_db)):
    nuevo_vehiculo = Vehiculo(**vehiculo.dict())
    db.add(nuevo_vehiculo)
    db.commit()
    db.refresh(nuevo_vehiculo)
    return nuevo_vehiculo
