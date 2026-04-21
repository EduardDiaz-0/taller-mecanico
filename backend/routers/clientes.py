from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.schemas import ClienteCreate, ClienteResponse
from services import cliente_service
from typing import List

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.get("/", response_model=List[ClienteResponse])
def listar(db: Session = Depends(get_db)):
    return cliente_service.listar_clientes(db)

@router.post("/", response_model=ClienteResponse, status_code=201)
def crear(data: ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.crear_cliente(db, data)

@router.get("/{id}", response_model=ClienteResponse)
def obtener(id: int, db: Session = Depends(get_db)):
    try:
        return cliente_service.obtener_cliente(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}")
def eliminar(id: int, db: Session = Depends(get_db)):
    try:
        cliente_service.eliminar_cliente(db, id)
        return {"mensaje": "Cliente eliminado exitosamente"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
