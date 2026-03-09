from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate

router = APIRouter()

@router.get("/clientes")
def get_clientes(db: Session = Depends(get_db)):
    return db.query(Cliente).all()

@router.post("/clientes")
def create_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    nuevo_cliente = Cliente(**cliente.dict())
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)
    return nuevo_cliente

