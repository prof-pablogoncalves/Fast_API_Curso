from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import session
from database import Base, SessaoLocal, engine
from models import ClienteDb
from schemas import ClienteCreate, ClienteResposta

Base.metadata.create_all(bind=engine)
app = FastAPI()
def abre_db():
    db = SessaoLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/clientes/", response_model=ClienteResposta)
def cria_cliente(cliente: ClienteCreate, db: session = Depends(abre_db)):
    db_cliente = ClienteDb(
        id_cliente=cliente.id,
        nome_cliente=cliente.nome,
        endereco_cliente=cliente.endereco,
        telefone_cliente=cliente.telefone
    )
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

@app.get("/clientes/{cliente_id}", response_model=ClienteResposta)
def le_cliente(cliente_id: int, db: session = Depends(abre_db)):
    db_cliente = db.query(ClienteDb).filter(ClienteDb.id_cliente == cliente_id).first()
    if db_cliente is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado....")
    return db_cliente