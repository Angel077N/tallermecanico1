from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.orden_servicio import OrdenServicio
from app.schemas.orden_servicio import OrdenServicioCreate

router = APIRouter()

@router.get("/ordenes")
def get_ordenes(db: Session = Depends(get_db)):
    return db.query(OrdenServicio).all()

@router.post("/ordenes")
def create_orden(orden: OrdenServicioCreate, db: Session = Depends(get_db)):
    nueva_orden = OrdenServicio(**orden.dict())
    db.add(nueva_orden)
    db.commit()
    db.refresh(nueva_orden)
    return nueva_orden

