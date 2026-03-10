from fastapi import FastAPI
from app.db.database import Base, engine
from app.routers import mascota

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Veterinaria La Mascota")

app.include_router(mascota.router)