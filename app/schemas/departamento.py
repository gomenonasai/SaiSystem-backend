from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class DepartamentoBase(BaseModel):
    nombre: str
    empresa_id: Optional[UUID] = None  # puede estar en una empresa o no

class DepartamentoCreate(DepartamentoBase):
    instancia_id: UUID

class DepartamentoResponse(DepartamentoBase):
    id: UUID
    instancia_id: UUID
    creado_en: datetime

    class Config:
        from_attributes = True