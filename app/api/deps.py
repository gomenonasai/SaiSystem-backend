from typing import Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import SECRET_KEY, ALGORITHM
from app.models.instancia import Instancia

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def obtener_instancia_actual(
    token: str = Depends(oauth2_scheme), 
    db: Session = Depends(get_db)
) -> Instancia:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales de la instancia",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        instancia_id: Optional[str] = payload.get("instancia_id")
        
        if instancia_id is None:
            raise credentials_exception
            
    except JWTError:
        raise credentials_exception

    instancia = db.query(Instancia).filter(Instancia.id == instancia_id).first()
    if instancia is None or not bool(instancia.activa):
        raise credentials_exception
        
    return instancia