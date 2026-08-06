from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Empresa(Base):
    __tablename__ = "empresas"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # empresa pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)
    
    nombre = Column(String(150), nullable=False)
    rut = Column(String(20), nullable=True)
    creado_en = Column(DateTime, default=datetime.utcnow)
    