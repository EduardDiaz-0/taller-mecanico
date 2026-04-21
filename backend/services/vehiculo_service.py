from sqlalchemy.orm import Session
from repositories import vehiculo_repository, cliente_repository
from schemas.schemas import VehiculoCreate

def listar_vehiculos(db: Session):
    return vehiculo_repository.get_all(db)

def obtener_vehiculo(db: Session, placa: str):
    v = vehiculo_repository.get_by_placa(db, placa)
    if not v:
        raise ValueError("Vehiculo no encontrado")
    return v

def crear_vehiculo(db: Session, data: VehiculoCreate):
    if not cliente_repository.get_by_id(db, data.cliente_id):
        raise ValueError("El cliente con ese ID no existe")
    if vehiculo_repository.get_by_placa(db, data.placa):
        raise ValueError("Ya existe un vehiculo con esa placa")
    return vehiculo_repository.create(db, data)

def eliminar_vehiculo(db: Session, placa: str):
    v = vehiculo_repository.delete(db, placa)
    if not v:
        raise ValueError("Vehiculo no encontrado")
    return v
