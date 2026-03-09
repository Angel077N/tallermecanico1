from sqlalchemy import Column, Integer, String, ForeignKey
from app.config.database import Base

class OrdenServicio(Base):
    __tablename__ = "ordenes_servicio"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String(200))
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"))
