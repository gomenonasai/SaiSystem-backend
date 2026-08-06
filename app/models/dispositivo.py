from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Dispositivo(Base):
    __tablename__ = "dispositivos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # dispositivo pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    
    nombre = Column(String(100), nullable=False) 
    ip = Column(String(20), nullable=True)        
    numero_serie = Column(String(100), nullable=True, index=True)
    modelo = Column(String(100), nullable=True) 
    estado = Column(String(20), default="offline") 
    creado_en = Column(DateTime, default=datetime.utcnow)