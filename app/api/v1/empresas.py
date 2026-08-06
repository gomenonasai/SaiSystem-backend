from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db 
from app.models.empresa import Empresa
from app.models.instancia import Instancia
from app.schemas.empresa import EmpresaCreate, EmpresaResponse
from app.api.deps import obtener_instancia_actual

router = APIRouter(prefix="/empresas", tags=["Empresas"])

@router.post("/", response_model=EmpresaResponse, status_code=status.HTTP_201_CREATED)
def crear_empresa(
    empresa_in: EmpresaCreate,
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    nueva_empresa = Empresa(
        **empresa_in.model_dump(),
        instancia_id=instancia_actual.id
    )
    db.add(nueva_empresa)
    db.commit()
    db.refresh(nueva_empresa)
    return nueva_empresa

@router.get("/", response_model=List[EmpresaResponse])
def listar_empresas(
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    return db.query(Empresa).filter(Empresa.instancia_id == instancia_actual.id).all()
