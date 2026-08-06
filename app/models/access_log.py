from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class AccessLog(Base):
    __tablename__ = "access_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)

    # pertenece a un usuario y un dispositivo
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="SET NULL"), nullable=True, index=True)
    dispositivo_id = Column(UUID(as_uuid=True), ForeignKey("dispositivos.id", ondelete="SET NULL"), nullable=True)
    
    credencial_usada = Column(String(255), nullable=True)
    tipo_evento = Column(String(50), nullable=False) # autorizado, no autorizado, error 
    denial_reason = Column(String(255), nullable=True) 
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)