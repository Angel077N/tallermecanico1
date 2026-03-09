from pydantic import BaseModel

class VehiculoBase(BaseModel):
    marca: str
    modelo: str
    cliente_id: int

class VehiculoCreate(VehiculoBase):
    pass

class Vehiculo(VehiculoBase):
    id: int

    class Config:
        from_attributes = True
