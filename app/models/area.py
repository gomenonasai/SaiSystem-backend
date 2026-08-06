from sqlalchemy import Column, String, Integer, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Area(Base):
    __tablename__ = "areas"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # área partenece a una instancia y tiene por lo menos un dispositivo asociado
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    dispositivo_id = Column(UUID(as_uuid=True), ForeignKey("dispositivos.id", ondelete="CASCADE"), nullable=False)
    
    nombre = Column(String(100), nullable=False) 
    numero_relay = Column(Integer, default=1)      
    creado_en = Column(DateTime, default=datetime.utcnow)