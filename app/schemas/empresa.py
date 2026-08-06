from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class EmpresaBase(BaseModel):
    nombre: str
    rut: Optional[str] = None

class EmpresaCreate(EmpresaBase):
    pass

class EmpresaResponse(EmpresaBase):
    id: UUID
    instancia_id: UUID
    creado_en: datetime
    
    class Config:
        from_attributes = True
