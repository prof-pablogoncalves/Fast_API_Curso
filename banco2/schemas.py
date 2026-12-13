from pydantic import BaseModel, Field

class ClienteBase(BaseModel):
    nome: str = Field(alias="nome_cliente")
    endereco: str = Field(alias="endereco_cliente")
    telefone: str = Field(alias="telefone_cliente")

class ClienteCreate(ClienteBase):
    pass

class ClienteResposta(ClienteBase):
    id: int = Field(alias="id_cliente")

    class Config:
        orm_mode = True
        allow_population_by_field_name = True   # Pydantic v1