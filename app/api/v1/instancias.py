from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.instancia import Instancia
from app.schemas.instancia import InstanciaCreate, InstanciaResponse
from app.core.security import obtener_password_hash

router = APIRouter(prefix="/instancias", tags=["Instancias (Clientes)"])

# crear una nueva instancia (cliente)
@router.post("/", response_model=InstanciaResponse, status_code=status.HTTP_201_CREATED)
def crear_instancia(instancia_in: InstanciaCreate, db: Session = Depends(get_db)):

    # verificar que el email no esté registrado
    instancia_existente = db.query(Instancia).filter(Instancia.email == instancia_in.email).first()
    if instancia_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un cliente registrado con este email"
        )

    datos_instancia = instancia_in.model_dump()
    password_plano = datos_instancia.pop("password")
    
    nueva_instancia = Instancia(
        **datos_instancia,
        password_hash=obtener_password_hash(password_plano)
    )
    
    db.add(nueva_instancia)
    db.commit()
    db.refresh(nueva_instancia)
    return nueva_instancia

# obtener todas las instancias 
@router.get("/", response_model=List[InstanciaResponse])
def listar_instancias(db: Session = Depends(get_db)):
    return db.query(Instancia).all()