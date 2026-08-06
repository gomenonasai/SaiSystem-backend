from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID

class InstanciaBase(BaseModel):
    nombre_cliente: str
    rut_empresa: Optional[str] = None
    email: EmailStr

class InstanciaCreate(InstanciaBase):
    password: str

class InstanciaResponse(InstanciaBase):
    id: UUID
    activa: bool
    creado_en: datetime

    class Config:
        from_attributes = True 