from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
async def root():
    return {"msg": "Bienvenido al backend del marketplace 🚀"}


@app.get("/usuarios")
async def get_usuarios():
    return {"Jesus":"123", "Pedro":"6113", "usuario3":""}