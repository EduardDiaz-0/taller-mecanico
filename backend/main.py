from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import clientes, vehiculos

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Taller Mecanico API",
    description="Sistema de Gestion de Clientes y Vehiculos",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(clientes.router)
app.include_router(vehiculos.router)

@app.get("/")
def root():
    return {"mensaje": "API del Taller Mecanico funcionando"}
