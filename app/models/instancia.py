from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Instancia(Base):
    __tablename__ = "instancias"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nombre_cliente = Column(String(150), nullable=False)
    rut_empresa = Column(String(20), nullable=True)
    email = Column(String(150), nullable=False, unique=True, index=True)
    password_hash = Column(String(255), nullable=False)

    activa = Column(Boolean, default=True)
    creado_en = Column(DateTime, default=datetime.utcnow)