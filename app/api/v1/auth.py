from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.instancia import Instancia
from app.core.security import verificar_password, crear_access_token
from app.schemas.auth import TokenResponse

router = APIRouter(prefix="/auth", tags=["Autenticación"])

@router.post("/login", response_model=TokenResponse)
def login_instancia(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    instancia = db.query(Instancia).filter(Instancia.email == form_data.username).first()
    
    if not instancia or not verificar_password(form_data.password, str(instancia.password_hash)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Credenciales de cliente incorrectas"
        )

    token_payload = {
        "sub": str(instancia.id),
        "instancia_id": str(instancia.id),
        "nombre_cliente": instancia.nombre_cliente
    }
    
    access_token = crear_access_token(data=token_payload)
    return {"access_token": access_token, "token_type": "bearer"}