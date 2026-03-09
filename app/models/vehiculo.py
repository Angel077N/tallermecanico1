from sqlalchemy import Column, Integer, String, ForeignKey
from app.config.database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True, index=True)
    marca = Column(String(50))
    modelo = Column(String(50))
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
