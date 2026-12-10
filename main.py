from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from typing import List

app = FastAPI(
    title="API de Estudiantes",
    description="Sistema de notas UJAP",
    version="1.0.0",
)


class EstudianteIn(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50)
    nota: float = Field(..., ge=0, le=20)
    activo: bool = True
    cedula: str = Field(..., min_length=7, max_length=8)

    @field_validator("cedula")
    @classmethod
    def validar_cedula(cls, v: str) -> str:
        if not v.isdigit():
            raise ValueError("La cédula debe contener solo dígitos")
        return v

    @field_validator("nota")
    @classmethod
    def redondear_nota(cls, v: float) -> float:
        return round(v, 2)


class EstudianteOut(EstudianteIn):
    id: int
    letra: str


db: List[dict] = []
contador: int = 0


def calcular_letra(nota: float) -> str:
    if nota >= 17:
        return "A"
    if nota >= 14:
        return "B"
    if nota >= 10:
        return "C"
    return "F"


@app.get("/")
def bienvenida():
    return {"mensaje": "¡API funcionando!", "version": "1.0.0"}


@app.get("/salud")
def salud():
    return {"estado": "OK"}


@app.get("/hola/{nombre}")
def saludar(nombre: str):
    return {"saludo": f"Hola, {nombre}!"}


@app.post("/estudiantes", response_model=EstudianteOut, status_code=201)
def crear_estudiante(estudiante: EstudianteIn):
    global contador
    contador += 1
    nuevo = {
        "id": contador,
        **estudiante.model_dump(),
        "letra": calcular_letra(estudiante.nota),
    }
    db.append(nuevo)
    return nuevo