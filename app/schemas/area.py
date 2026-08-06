from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


#nombre, numero_relay 
#pertenece a instancia y dispositivo 

class AreaBase(BaseModel):
    nombre: str
    numero_relay: Optional[int] = 1
    
class AreaCreate(AreaBase):
    instancia_id: UUID
    dispositivo_id: UUID
    
class AreaResponse(AreaBase):
    id: UUID
    instancia_id: UUID
    dispositivo_id: UUID
    creado_en: datetime
    
    class Config:
        from_attributes = True
    