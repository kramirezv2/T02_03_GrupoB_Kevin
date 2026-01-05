from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from .database import get_db
from . import schemas
from .services import ClienteService, ReservaService

router = APIRouter()
cliente_service = ClienteService()
reserva_service = ReservaService()

@router.post("/clientes/", response_model=schemas.ClienteResponse, tags=["Clientes"])
def crear_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return cliente_service.registrar_cliente(db, cliente)

@router.get("/clientes/", response_model=List[schemas.ClienteResponse], tags=["Clientes"])
def listar_clientes(db: Session = Depends(get_db)):
    return cliente_service.obtener_clientes(db)

@router.post("/reservas/", response_model=schemas.ReservaResponse, tags=["Reservas"])
def crear_reserva(reserva: schemas.ReservaCreate, db: Session = Depends(get_db)):
    return reserva_service.crear_reserva(db, reserva)