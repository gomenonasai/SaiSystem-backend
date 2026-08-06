from fastapi import FastAPI
from app.database import engine, Base

# modelos
from app.models.usuario import Usuario
from app.models.instancia import Instancia
from app.models.empresa import Empresa
from app.models.departamento import Departamento
from app.models.usuario import Usuario
from app.models.dispositivo import Dispositivo
from app.models.area import Area
from app.models.credencial import Credencial
from app.models.horario import Horario, HorarioDetalle
from app.models.regla_acceso import ReglaNivelAcceso, UsuarioNivelAcceso
from app.models.access_log import AccessLog
from app.models.dispositivo import Dispositivo 

from app.api.v1.dispositivos import router as router_dispositivos
from app.api.v1.instancias import router as router_instancias
from app.api.v1.usuarios import router as router_usuarios
from app.api.v1.auth import router as router_auth
from app.api.v1.areas import router as router_areas

# tablas en postgres
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Control de Acceso",
    version="1.0.0",
    description="Backend"
)

app.include_router(router_instancias, prefix="/api/v1")
app.include_router(router_usuarios, prefix="/api/v1")
app.include_router(router_auth, prefix="/api/v1")
app.include_router(router_dispositivos, prefix="/api/v1")
app.include_router(router_areas, prefix="/api/v1")
@app.get("/")

def read_root():
    return {"mensaje": "sincronización modelos"}