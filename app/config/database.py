from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# conexión a MySQL
DATABASE_URL = "mysql+pymysql://apiuser:1234@localhost/taller"

# crear engine
engine = create_engine(
    DATABASE_URL
)

# crear sesión de base de datos
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# base para los modelos
Base = declarative_base()

# dependencia para FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
