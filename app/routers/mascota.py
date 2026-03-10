from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.mascota import MascotaCreate, MascotaUpdate, MascotaResponse
from app.services import mascota as service
from typing import List

router = APIRouter(prefix="/mascotas", tags=["Mascotas"])

@router.get("/", response_model=List[MascotaResponse])
def get_all(db: Session = Depends(get_db)):
    return service.get_all(db)

@router.get("/{mascota_id}", response_model=MascotaResponse)
def get_by_id(mascota_id: int, db: Session = Depends(get_db)):
    mascota = service.get_by_id(db, mascota_id)
    if not mascota:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return mascota

@router.post("/", response_model=MascotaResponse, status_code=201)
def create(mascota: MascotaCreate, db: Session = Depends(get_db)):
    return service.create(db, mascota)

@router.put("/{mascota_id}", response_model=MascotaResponse)
def update(mascota_id: int, mascota: MascotaUpdate, db: Session = Depends(get_db)):
    updated = service.update(db, mascota_id, mascota)
    if not updated:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return updated

@router.delete("/{mascota_id}", response_model=MascotaResponse)
def delete(mascota_id: int, db: Session = Depends(get_db)):
    deleted = service.delete(db, mascota_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Mascota no encontrada")
    return deleted