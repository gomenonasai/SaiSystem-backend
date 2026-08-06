from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Departamento(Base):
    __tablename__ = "departamentos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # un departamento pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # departamento puede o no pertenecer a una empresa
    empresa_id = Column(UUID(as_uuid=True), ForeignKey("empresas.id", ondelete="SET NULL"), nullable=True)
    
    nombre = Column(String(100), nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)