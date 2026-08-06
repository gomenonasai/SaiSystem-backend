from sqlalchemy import Column, String, Integer, Time, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.database import Base

class Horario(Base):
    __tablename__ = "horarios"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # pertenece a una instancia
    instancia_id = Column(UUID(as_uuid=True), ForeignKey("instancias.id", ondelete="CASCADE"), nullable=False, index=True)

    nombre = Column(String(100), nullable=False) 
    creado_en = Column(DateTime, default=datetime.utcnow)

class HorarioDetalle(Base):
    __tablename__ = "horario_detalles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    horario_id = Column(UUID(as_uuid=True), ForeignKey("horarios.id", ondelete="CASCADE"), nullable=False)
    
    dia_semana = Column(Integer, nullable=False)  
    tiempo_inicio = Column(Time, nullable=False)  
    tiempo_final = Column(Time, nullable=False)  
    
    