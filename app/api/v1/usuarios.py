from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.usuario import Usuario
from app.models.instancia import Instancia
from app.schemas.usuario import UsuarioCreate, UsuarioResponse
from app.api.deps import obtener_instancia_actual

router = APIRouter(prefix="/usuarios", tags=["Usuarios (Empleados)"])

# crear usuario y asignarlo a una instancia
@router.post("/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(
    usuario_in: UsuarioCreate, 
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual) # se obtiene la instancia
):
    nuevo_usuario = Usuario(
        **usuario_in.model_dump(),
        instancia_id=instancia_actual.id # se asigna la instancia logueada al nuevo usuario
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

# obtener usuarios pertenecientes a la instancia 
@router.get("/", response_model=List[UsuarioResponse])
def listar_mis_usuarios(
    db: Session = Depends(get_db),
    instancia_actual: Instancia = Depends(obtener_instancia_actual)
):
    # devuelve solo los usuarios de la instancia actual
    return db.query(Usuario).filter(Usuario.instancia_id == instancia_actual.id).all()