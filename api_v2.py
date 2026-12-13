#exemplo de CRUD completo ainda em memória
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app=FastAPI()
class item(BaseModel):
    id:int
    nome:str
    preco: float

banco_de_dados: dict[int,item] = {} #usamos um dicionario para simular um banco de dados em memória

@app.post("/itens", response_model=item, status_code=201)
def criar_item(item: item):
    if item.id in banco_de_dados:
        raise HTTPException(status_code=400, detail="Item já existe")
    banco_de_dados[item.id] = item
    return item

@app.get("/itens", response_model=list[item])
def listar_itens():
    return list(banco_de_dados.values())

@app.get("/itens/{item_id}", response_model=item)
def obter_item(item_id: int):
    if item_id not in banco_de_dados:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return banco_de_dados[item_id]

@app.put("/itens/{item_id}", response_model=item)
def atualizar_item(item_id: int, item: item):
    if item_id not in banco_de_dados:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    banco_de_dados[item_id] = item
    return item

@app.delete("/itens/{item_id}")
def excluir_item(item_id: int):
    if item_id not in banco_de_dados:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    del banco_de_dados[item_id]
    return {"detail": "Item excluído com sucesso"}
