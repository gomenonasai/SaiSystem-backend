from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.credencial import Credencial
from app.models.usuario import Usuario
from app.models.instancia import Instancia

from app.schemas.credencial import CredencialCreate, CredencialResponse
from app.api.deps import obtener_instancia_actual


router = APIRouter(prefix="/credenciales", tags=["Credenciales de Usuarios"])

@router.post("/", response_model=CredencialResponse, status_code=status.HTTP_201_CREATED)

def crear_credencial(
    credencial_in: CredencialCreate,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    
    nueva_credencial = Credencial(
        **credencial_in.model_dump(),
        instancia_id=instancia_actual.id
    )
    
    db.add(nueva_credencial)
    db.commit()
    db.refresh(nueva_credencial)
    return nueva_credencial

@router.get("/", response_model=List[CredencialResponse])
def listar_credenciales(
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    return db.query(Credencial).filter(Credencial.instancia_id == instancia_actual.id).all()

@router.delete("/{credencial_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_credencial(
    credencial_id: UUID,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    credencial = db.query(Credencial).filter(
        Credencial.id == credencial_id,
        Credencial.instancia_id == instancia_actual.id
    ).first()
    
    if not credencial:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Credencial no encontrada"
        )
        
    db.delete(credencial)
    db.commit()
    return None