from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class ReglaNivelAcceso(Base):
    __tablename__ = "reglas_nivel_acceso"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)

    # tiene un área y horario asignado
    nombre = Column(String(100), nullable=False) 
    area_id = Column(UUID(as_uuid=True), ForeignKey("areas.id", ondelete="CASCADE"), nullable=False)
    horario_id = Column(UUID(as_uuid=True), ForeignKey("horarios.id", ondelete="CASCADE"), nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)

class UsuarioNivelAcceso(Base):
    __tablename__ = "usuario_nivel_acceso"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    usuario_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False, index=True)
    regla_id = Column(UUID(as_uuid=True), ForeignKey("reglas_nivel_acceso.id", ondelete="CASCADE"), nullable=False)
    creado_en = Column(DateTime, default=datetime.utcnow)