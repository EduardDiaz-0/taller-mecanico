from sqlalchemy.orm import Session
from models.models import Cliente
from schemas.schemas import ClienteCreate

def get_all(db: Session):
    return db.query(Cliente).all()

def get_by_id(db: Session, cliente_id: int):
    return db.query(Cliente).filter(Cliente.id == cliente_id).first()

def create(db: Session, data: ClienteCreate):
    cliente = Cliente(**data.dict())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente

def delete(db: Session, cliente_id: int):
    cliente = get_by_id(db, cliente_id)
    if cliente:
        db.delete(cliente)
        db.commit()
    return cliente
