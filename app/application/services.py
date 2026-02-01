from typing import List
from app.domain.models import User, Order
from app.domain.ports import UserRepository, OrderRepository

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def crear_usuario(self, nombre: str, email: str) -> User:
        user = User(nombre=nombre, email=email)
        return self.repo.save(user)

    def listar_usuarios(self) -> List[User]:
        return self.repo.get_all()

class OrderService:
    def __init__(self, repo: OrderRepository):
        self.repo = repo

    def crear_pedido(self, user_id: int, producto: str, cantidad: int) -> Order:
        order = Order(user_id=user_id, producto=producto, cantidad=cantidad)
        return self.repo.save(order)

    def listar_pedidos_usuario(self, user_id: int) -> List[Order]:
        return self.repo.get_by_user(user_id)