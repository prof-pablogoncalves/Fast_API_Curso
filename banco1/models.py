from sqlalchemy import Column, Integer, String, Float
from database import Base

class ItemDB(Base):
    __tablename__ = "itens"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), index=True, nullable=False)
    preco = Column(Float, nullable=False)