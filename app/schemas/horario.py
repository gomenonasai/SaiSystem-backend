from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

# nombre, ip, numero_serie, modelo, estado, instancia

class Horario(Base):
    __tablename__ = "horarios"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    
    nombre = Column(String(100), nulleable=False)
    
