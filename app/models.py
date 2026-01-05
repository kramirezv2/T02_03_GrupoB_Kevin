from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
#Modelo que representa la tabla clientes en la BD.
class Cliente(Base):
    __tablename__ = "clientes"
    id_cliente = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    identificacion = Column(String, unique=True)
    correo = Column(String)
    # Relación
    reservas = relationship("Reserva", back_populates="cliente")

class Habitacion(Base):
    __tablename__ = "habitaciones"
    id_habitacion = Column(Integer, primary_key=True, index=True)
    numero = Column(Integer)
    tipo = Column(String)
    tarifa = Column(Float)
    estado = Column(String) # Disponible, Ocupada
    reservas = relationship("Reserva", back_populates="habitacion")

class Reserva(Base):
    __tablename__ = "reservas"
    id_reserva = Column(Integer, primary_key=True, index=True)
    fecha_inicio = Column(Date)
    fecha_fin = Column(Date)
    estado = Column(String) 
    # Claves foráneas
    id_cliente = Column(Integer, ForeignKey("clientes.id_cliente"))
    id_habitacion = Column(Integer, ForeignKey("habitaciones.id_habitacion"))
    
    cliente = relationship("Cliente", back_populates="reservas")
    habitacion = relationship("Habitacion", back_populates="reservas")