from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.dispositivo import Dispositivo
from app.models.instancia import Instancia
from app.models.horario import Horario

