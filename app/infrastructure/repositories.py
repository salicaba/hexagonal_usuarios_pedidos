from typing import List
from app.domain.models import User, Order
from app.domain.ports import UserRepository, OrderRepository

class InMemoryUserRepo(UserRepository):
    def __init__(self):
        self.users = []
        self.counter = 1

    def save(self, user: User) -> User:
        user.id = self.counter
        self.users.append(user)
        self.counter += 1
        return user

    def get_all(self) -> List[User]:
        return self.users

class InMemoryOrderRepo(OrderRepository):
    def __init__(self):
        self.orders = []
        self.counter = 1

    def save(self, order: Order) -> Order:
        order.id = self.counter
        self.orders.append(order)
        self.counter += 1
        return order

    def get_by_user(self, user_id: int) -> List[Order]:
        return [o for o in self.orders if o.user_id == user_id]