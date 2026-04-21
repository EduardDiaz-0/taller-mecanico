from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.schemas import VehiculoCreate, VehiculoResponse
from services import vehiculo_service
from typing import List

router = APIRouter(prefix="/vehiculos", tags=["Vehiculos"])

@router.get("/", response_model=List[VehiculoResponse])
def listar(db: Session = Depends(get_db)):
    return vehiculo_service.listar_vehiculos(db)

@router.post("/", response_model=VehiculoResponse, status_code=201)
def crear(data: VehiculoCreate, db: Session = Depends(get_db)):
    try:
        return vehiculo_service.crear_vehiculo(db, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{placa}", response_model=VehiculoResponse)
def obtener(placa: str, db: Session = Depends(get_db)):
    try:
        return vehiculo_service.obtener_vehiculo(db, placa)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{placa}")
def eliminar(placa: str, db: Session = Depends(get_db)):
    try:
        vehiculo_service.eliminar_vehiculo(db, placa)
        return {"mensaje": "Vehiculo eliminado exitosamente"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
