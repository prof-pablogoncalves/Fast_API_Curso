from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, ItemDB
from schemas import ItemCreate, ItemResponse

# Cria as tabelas na base de dados automaticamente se não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Dependência: fornece e fecha uma sessão de banco de dados por requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. Rota POST - Criar item
@app.post("/itens", response_model=ItemResponse, status_code=201)
def criar_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item = ItemDB(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# 2. Rota GET - Listar itens (com paginação)
@app.get("/itens", response_model=list[ItemResponse])
def listar_itens(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    itens = db.query(ItemDB).offset(skip).limit(limit).all()
    return itens

# 3. Rota GET - Obter item por ID
@app.get("/itens/{item_id}", response_model=ItemResponse)
def obter_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(ItemDB).filter(ItemDB.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item

# 4. Rota PUT - Atualizar item
@app.put("/itens/{item_id}", response_model=ItemResponse)
def atualizar_item(item_id: int, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(ItemDB).filter(ItemDB.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    for key, value in item.dict().items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

# 5. Rota DELETE - Excluir item
@app.delete("/itens/{item_id}", status_code=204)
def excluir_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(ItemDB).filter(ItemDB.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    db.delete(db_item)
    db.commit()
    return None