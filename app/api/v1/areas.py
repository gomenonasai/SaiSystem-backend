from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.dispositivo import Dispositivo
from app.models.instancia import Instancia
from app.models.area import Area
from app.schemas.area import AreaCreate, AreaResponse
from app.api.deps import obtener_instancia_actual

router = APIRouter(prefix="/areas", tags=["Áreas"])

@router.post("/", response_model=AreaResponse, status_code=status.HTTP_201_CREATED)

def crear_area(
    area_in: AreaCreate,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    nueva_area = Area(
        **area_in.model_dump(),
        instancia_id=instancia_actual.id
    )
    
    db.add(nueva_area)
    db.commit()
    db.refresh(nueva_area)
    return nueva_area

@router.get("/", response_model=List[AreaResponse])
def listar_areas(
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    return db.query(Area).filter(Area.instancia_id == instancia_actual.id).all()

@router.delete("/{area_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_area(
    area_id: UUID,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    area = db.query(Area).filter(
        Area.id == area_id,
        Area.instancia_id == instancia_actual.id
    ).first()
    
    if not area:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Área no encontrada"
        )
            
    db.delete(area)
    db.commit()
    return None