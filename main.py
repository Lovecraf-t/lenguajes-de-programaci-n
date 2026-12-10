from fastapi import FastAPI

app = FastAPI(
    title="API de Estudiantes",
    description="Sistema de notas UJAP",
    version="1.0.0",
)


@app.get("/")
def bienvenida():
    return {"mensaje": "¡API funcionando!", "version": "1.0.0"}


@app.get("/salud")
def salud():
    return {"estado": "OK"}


@app.get("/hola/{nombre}")
def saludar(nombre: str):
    return {"saludo": f"Hola, {nombre}!"}