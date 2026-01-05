from sqlalchemy.orm import Session
from .repositories import ClienteRepository, HabitacionRepository, ReservaRepository

class ClienteService:
    def __init__(self):
        self.repo = ClienteRepository()

    def obtener_clientes(self, db: Session):
        # Nuevo comentario
        return self.repo.get_all(db)

    def registrar_cliente(self, db: Session, datos):
        # Aquí podrías validar si la identificación ya existe
        return self.repo.create(db, datos)

class ReservaService:
    def __init__(self):
        self.repo = ReservaRepository()

    def crear_reserva(self, db: Session, datos):
        # Aquí iría la lógica de verificar fechas disponibles
        datos.estado = "Confirmada" # Lógica de negocio simple
        return self.repo.create(db, datos)