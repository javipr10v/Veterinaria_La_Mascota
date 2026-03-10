from sqlalchemy.orm import Session
from app.models.mascota import Mascota
from app.schemas.mascota import MascotaCreate, MascotaUpdate

def get_all(db: Session):
    return db.query(Mascota).all()

def get_by_id(db: Session, mascota_id: int):
    return db.query(Mascota).filter(Mascota.id == mascota_id).first()

def create(db: Session, mascota: MascotaCreate):
    db_mascota = Mascota(**mascota.model_dump())
    db.add(db_mascota)
    db.commit()
    db.refresh(db_mascota)
    return db_mascota

def update(db: Session, mascota_id: int, mascota: MascotaUpdate):
    db_mascota = get_by_id(db, mascota_id)
    if db_mascota:
        for key, value in mascota.model_dump().items():
            setattr(db_mascota, key, value)
        db.commit()
        db.refresh(db_mascota)
    return db_mascota

def delete(db: Session, mascota_id: int):
    db_mascota = get_by_id(db, mascota_id)
    if db_mascota:
        db.delete(db_mascota)
        db.commit()
    return db_mascota