from pydantic import BaseModel

class ItemBase(BaseModel):
    nome: str
    preco: float

class ItemCreate(ItemBase):
    pass  # Usado na criação (POST/PUT), sem o campo ID

class ItemResponse(ItemBase):
    id: int

    class Config:
        orm_mode = True  # Permite converter objetos ORM para Pydantic