from sqlalchemy.orm import Session
from . import models

class ClienteRepository:
    def get_all(self, db: Session):
        return db.query(models.Cliente).all()
    
    def create(self, db: Session, cliente_data):
        db_cliente = models.Cliente(**cliente_data.dict())
        db.add(db_cliente)
        db.commit()
        db.refresh(db_cliente)
        return db_cliente

class HabitacionRepository:
    def get_all(self, db: Session):
        return db.query(models.Habitacion).all()
    
    def create(self, db: Session, habitacion_data):
        db_habitacion = models.Habitacion(**habitacion_data.dict())
        db.add(db_habitacion)
        db.commit()
        db.refresh(db_habitacion)
        return db_habitacion

class ReservaRepository:
    def create(self, db: Session, reserva_data):
        db_reserva = models.Reserva(**reserva_data.dict())
        db.add(db_reserva)
        db.commit()
        db.refresh(db_reserva)
        return db_reserva  