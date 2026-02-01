from fastapi import FastAPI
from fastapi.responses import RedirectResponse 
from app.infrastructure.repositories import InMemoryUserRepo, InMemoryOrderRepo
from app.application.services import UserService, OrderService
from app.domain.models import User, Order

app = FastAPI()

@app.get("/")
def main():
    return RedirectResponse(url="/docs")

user_repo = InMemoryUserRepo()
order_repo = InMemoryOrderRepo()

user_service = UserService(user_repo)
order_service = OrderService(order_repo)

@app.post("/usuarios/", response_model=User)
def crear_usuario(user: User):
    return user_service.crear_usuario(user.nombre, user.email)

@app.get("/usuarios/", response_model=list[User])
def obtener_usuarios():
    return user_service.listar_usuarios()

@app.post("/pedidos/", response_model=Order)
def crear_pedido(order: Order):
    return order_service.crear_pedido(order.user_id, order.producto, order.cantidad)

@app.get("/usuarios/{user_id}/pedidos", response_model=list[Order])
def obtener_pedidos(user_id: int):
    return order_service.listar_pedidos_usuario(user_id)