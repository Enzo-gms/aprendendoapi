from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from  src.connection import Base

class TipoGasto(Base):
    __tablename__ = "TipoGasto"

    id = Column(Integer, primary_Key=True, autoincrement=True)
    descricao = Column(String(50), nullable=False,unique=True)

    registro = relationship("Registro", back_populates="TipoGasto", cascade="all, delete-orpham")