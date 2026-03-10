from sqlalchemy.orm import Session
from app.repositories import mascota as repository
from app.schemas.mascota import MascotaCreate, MascotaUpdate

def get_all(db: Session):
    return repository.get_all(db)

def get_by_id(db: Session, mascota_id: int):
    return repository.get_by_id(db, mascota_id)

def create(db: Session, mascota: MascotaCreate):
    return repository.create(db, mascota)

def update(db: Session, mascota_id: int, mascota: MascotaUpdate):
    return repository.update(db, mascota_id, mascota)

def delete(db: Session, mascota_id: int):
    return repository.delete(db, mascota_id)