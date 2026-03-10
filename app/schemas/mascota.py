from pydantic import BaseModel

class MascotaBase(BaseModel):
    nombre: str
    especie: str
    nombre_dueno: str

class MascotaCreate(MascotaBase):
    pass

class MascotaUpdate(MascotaBase):
    pass

class MascotaResponse(MascotaBase):
    id: int

    class Config:
        from_attributes = True