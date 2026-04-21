from sqlalchemy.orm import Session
from models.models import Vehiculo
from schemas.schemas import VehiculoCreate

def get_all(db: Session):
    return db.query(Vehiculo).all()

def get_by_placa(db: Session, placa: str):
    return db.query(Vehiculo).filter(Vehiculo.placa == placa).first()

def create(db: Session, data: VehiculoCreate):
    vehiculo = Vehiculo(**data.dict())
    db.add(vehiculo)
    db.commit()
    db.refresh(vehiculo)
    return vehiculo

def delete(db: Session, placa: str):
    vehiculo = get_by_placa(db, placa)
    if vehiculo:
        db.delete(vehiculo)
        db.commit()
    return vehiculo
