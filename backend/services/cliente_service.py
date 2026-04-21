from sqlalchemy.orm import Session
from repositories import cliente_repository
from schemas.schemas import ClienteCreate

def listar_clientes(db: Session):
    return cliente_repository.get_all(db)

def obtener_cliente(db: Session, cliente_id: int):
    cliente = cliente_repository.get_by_id(db, cliente_id)
    if not cliente:
        raise ValueError("Cliente no encontrado")
    return cliente

def crear_cliente(db: Session, data: ClienteCreate):
    return cliente_repository.create(db, data)

def eliminar_cliente(db: Session, cliente_id: int):
    cliente = cliente_repository.delete(db, cliente_id)
    if not cliente:
        raise ValueError("Cliente no encontrado")
    return cliente
