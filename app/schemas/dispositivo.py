from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class DispositivoBase(BaseModel):
    nombre: str
    ip: Optional[str] = None
    numero_serie: Optional[str] = None
    modelo: Optional[str] = None
    estado: str = "offline"  

class DispositivoCreate(DispositivoBase):
    pass

class DispositivoResponse(DispositivoBase):
    id: UUID
    instancia_id: UUID
    creado_en: datetime

    class Config:
        from_attributes = True