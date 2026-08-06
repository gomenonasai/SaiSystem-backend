from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # un usuario pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # usuario puede o no pertenecer a una empresa y a un departamento
    empresa_id = Column(UUID(as_uuid=True), ForeignKey("empresas.id", ondelete="SET NULL"), nullable=True)
    departamento_id = Column(UUID(as_uuid=True), ForeignKey("departamentos.id", ondelete="SET NULL"), nullable=True)
    
    nombre = Column(String(100), nullable=False)
    rut = Column(String(20), nullable=False)
    email = Column(String(150), nullable=True)
    creado_en = Column(DateTime, default=datetime.utcnow)
    