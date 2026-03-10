from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Mascota(Base):
    __tablename__ = "mascotas"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    especie = Column(String, nullable=False)
    nombre_dueno = Column(String, nullable=False)