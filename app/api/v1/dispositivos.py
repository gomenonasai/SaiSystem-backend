from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.dispositivo import Dispositivo
from app.models.instancia import Instancia
from app.schemas.dispositivo import DispositivoCreate, DispositivoResponse
from app.api.deps import obtener_instancia_actual

router = APIRouter(prefix="/dispositivos", tags=["Dispositivos / Biométricos"])

@router.post("/", response_model=DispositivoResponse, status_code=status.HTTP_201_CREATED)
def crear_dispositivo(
    dispositivo_in: DispositivoCreate,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    nuevo_dispositivo = Dispositivo(
        **dispositivo_in.model_dump(),
        instancia_id=instancia_actual.id
    )
    db.add(nuevo_dispositivo)
    db.commit()
    db.refresh(nuevo_dispositivo)
    return nuevo_dispositivo

@router.get("/", response_model=List[DispositivoResponse])
def listar_dispositivos(
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    return db.query(Dispositivo).filter(Dispositivo.instancia_id == instancia_actual.id).all()

@router.delete("/{dispositivo_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_dispositivo(
    dispositivo_id: UUID,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    dispositivo = db.query(Dispositivo).filter(
        Dispositivo.id == dispositivo_id,
        Dispositivo.instancia_id == instancia_actual.id
    ).first()

    if not dispositivo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Dispositivo no encontrado"
        )

    db.delete(dispositivo)
    db.commit()
    return None