from sqlalchemy import Column, Integer, String, Float
from database import Base

class ClienteDb(Base):
    __tablename__ = "clientes"
    id_cliente = Column(Integer, primary_key=True, index=True)
    nome_cliente = Column(String(100), nullable=False)
    endereco_cliente = Column(String(100), nullable=False)
    telefone_cliente = Column(String(15), nullable=False)


                        