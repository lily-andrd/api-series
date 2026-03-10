
from sqlalchemy import Column, Integer, String
from app.database import Base

class SerieModel(Base):
    __tablaname__ = "serie"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(100), nullable=False)
    descricao = Column(String(255))
    ano_lacamento = Column(Integer)

class Config:
    from_attributes = True
 