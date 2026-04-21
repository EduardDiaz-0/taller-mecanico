from pydantic import BaseModel
from typing import Optional

# --- Cliente ---
class ClienteBase(BaseModel):
    nombre: str
    telefono: Optional[str] = None
    email: Optional[str] = None

class ClienteCreate(ClienteBase):
    pass

class ClienteResponse(ClienteBase):
    id: int

    class Config:
        from_attributes = True

# --- Vehiculo ---
class VehiculoBase(BaseModel):
    placa: str
    marca: str
    modelo: str
    cliente_id: int

class VehiculoCreate(VehiculoBase):
    pass

class VehiculoResponse(VehiculoBase):
    class Config:
        from_attributes = True
