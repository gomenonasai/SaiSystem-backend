#instancia, usuario, tipo, value, creado
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class CredencialBase(BaseModel):
    tipo: str
    value: str
    
class CredencialCreate(CredencialBase):
    pass

class CredencialResponse(CredencialBase):
    id: UUID
    instancia_id: UUID
    usuario_id: UUID
    creado_en: datetime
    
    class Config:
        from_attributes = True