from pydantic import BaseModel
from datetime import date

class ClienteCreate(BaseModel):
    nombre: str
    identificacion: str
    correo: str

class ClienteResponse(ClienteCreate):
    id_cliente: int
    class Config:
        orm_mode = True
# ReservaCreate
class ReservaCreate(BaseModel):
    fecha_inicio: date
    fecha_fin: date
    id_cliente: int
    id_habitacion: int
    estado: str = "Borrador"

class ReservaResponse(ReservaCreate):
    id_reserva: int
    class Config:
        orm_mode = True