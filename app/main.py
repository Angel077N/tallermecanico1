from fastapi import FastAPI
from app.config.database import engine, Base

from app.routers import clientes, vehiculos, ordenes

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(clientes.router)
app.include_router(vehiculos.router)
app.include_router(ordenes.router)

