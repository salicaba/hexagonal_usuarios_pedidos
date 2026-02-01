from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import List, Optional

from app.infrastructure.repositories import InMemoryUserRepo, InMemoryOrderRepo
from app.application.services import UserService, OrderService
from app.domain.models import User, Order

app = FastAPI()

@app.get("/")
def main():
    return RedirectResponse(url="/docs")

class Receta(BaseModel):
    id: int
    nombre: str
    ingredientes: List[str]

@app.get("/receta/{id}")
def consultar_receta(id: int):
    return {
        "mensaje": f"Consultando la receta {id}",
        "equipo_base": [
            "Sartén de teflón",
            "Cuchillo de chef",
            "Espátula"
        ]
    }

@app.post("/receta/")
def crear_receta(receta: Receta):
    return {
        "mensaje": "Receta recibida correctamente",
        "datos_recibidos": receta
    }

user_repo = InMemoryUserRepo()
order_repo = InMemoryOrderRepo()
user_service = UserService(user_repo)
order_service = OrderService(order_repo)

@app.post("/usuarios/", response_model=User)
def crear_usuario(user: User):
    return user_service.crear_usuario(user.nombre, user.email)

@app.get("/usuarios/", response_model=List[User])
def obtener_usuarios():
    return user_service.listar_usuarios()

@app.post("/pedidos/", response_model=Order)
def crear_pedido(order: Order):
    return order_service.crear_pedido(order.user_id, order.producto, order.cantidad)