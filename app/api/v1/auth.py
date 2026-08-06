from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.instancia import Instancia
from app.core.security import verificar_password, crear_access_token
from app.schemas.auth import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login", response_model=TokenResponse)
def login_instancia(credentials: LoginRequest, db: Session = Depends(get_db)):
    # buscar la instancia por su email 
    instancia = db.query(Instancia).filter(Instancia.email == credentials.email).first()
    if not instancia or not verificar_password(credentials.password, instancia.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Credenciales de cliente incorrectas"
        )

    # token almacena el id de la instancia
    token_payload = {
        "sub": str(instancia.id),
        "instancia_id": str(instancia.id),
        "nombre_cliente": instancia.nombre_cliente
    }
    
    access_token = crear_access_token(data=token_payload)
    return {"access_token": access_token, "token_type": "bearer"}