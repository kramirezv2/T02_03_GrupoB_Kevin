from fastapi import FastAPI
from .database import engine, Base
from .controllers import router

# Crear las tablas en la BD al iniciar
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Reservas Hotel Grupo B V1",
    description="Backend implementado con Arquitectura por Capas",
    version="1.0.0"
)

app.include_router(router)