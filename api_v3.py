from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
app = FastAPI()
# ---------------------------------------------------------------------------
# 1. MOLDE (Schema) — define o formato dos dados
# ---------------------------------------------------------------------------
class Produto(BaseModel):
    codigo: int
    nome: str
    preco: float

class ProdutoAtualizacaoParcial(BaseModel):
    nome: Optional[str] = None
    preco: Optional[float] = None
# ---------------------------------------------------------------------------
# 2. BANCO DE DADOS FALSO (dicionário em memória) - sem uso de listas
# ---------------------------------------------------------------------------
tabela_produtos: dict[int, Produto] = {}
# Explicação:
# - "tabela_produtos" é um dicionário que simula uma tabela de banco de dados
# - Chave:   int (o código do produto)
# - Valor:   Produto (o objeto completo)
# ---------------------------------------------------------------------------
# 3. ROTAS (CRUD)
# ---------------------------------------------------------------------------
# CREATE — Criar um novo produto
@app.post("/produtos", response_model=Produto, status_code=201)
def cadastrar_produto(dados_recebidos: Produto):
    if dados_recebidos.codigo in tabela_produtos:
        raise HTTPException(status_code=400, detail="Código já existe")
    tabela_produtos[dados_recebidos.codigo] = dados_recebidos
    return dados_recebidos
# READ ALL — Listar todos os produtos
@app.get("/produtos", response_model=List[Produto])
def listar_produtos():
    return list(tabela_produtos.values())
# READ ONE — Buscar um produto pelo código
@app.get("/produtos/{codigo_buscado}", response_model=Produto)
def buscar_produto(codigo_buscado: int):
    registro = tabela_produtos.get(codigo_buscado)
    if registro is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return registro
# UPDATE — Atualizar um produto existente
@app.put("/produtos/{codigo_buscado}", response_model=Produto)
def atualizar_produto(codigo_buscado: int, novos_dados: Produto):
    if codigo_buscado not in tabela_produtos:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    tabela_produtos[codigo_buscado] = novos_dados
    return novos_dados
# DELETE — Remover um produto
@app.delete("/produtos/{codigo_buscado}", status_code=204)
def remover_produto(codigo_buscado: int):
    if codigo_buscado not in tabela_produtos:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    del tabela_produtos[codigo_buscado]
    return None

@app.patch("/produtos/{codigo_buscado}", response_model=Produto)
def atualizar_parcialmente(codigo_buscado: int, mudancas: ProdutoAtualizacaoParcial):
    registro = tabela_produtos.get(codigo_buscado)
    if registro is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    # Só atualiza os campos que vieram preenchidos
    dados_atualizados = mudancas.model_dump(exclude_unset=True)
    for campo, valor in dados_atualizados.items():
        setattr(registro, campo, valor)

    tabela_produtos[codigo_buscado] = registro
    return registro