from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID

class UsuarioBase(BaseModel):
    nombre: str
    rut: str
    email: Optional[EmailStr] = None
    empresa_id: Optional[UUID] = None
    departamento_id: Optional[UUID] = None

class UsuarioCreate(UsuarioBase):
    instancia_id: UUID  # debe pertenecer a una instancia

class UsuarioResponse(UsuarioBase):
    id: UUID
    instancia_id: UUID
    creado_en: datetime

    class Config:
        from_attributes = True