from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Credencial(Base):
    __tablename__ = "credenciales"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # pertenece a una instancia y a un usuario
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False, index=True)
    
    tipo = Column(String(50), nullable=False) # tarjeta, huella, pin, rostro
    value = Column(String(255), nullable=False) # número de tarjeta, pin, etc
    creado_en = Column(DateTime, default=datetime.utcnow)
    
    