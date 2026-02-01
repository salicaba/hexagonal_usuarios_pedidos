from abc import ABC, abstractmethod
from typing import List
from app.domain.models import User, Order

class UserRepository(ABC):
    @abstractmethod
    def save(self, user: User) -> User: pass
    @abstractmethod
    def get_all(self) -> List[User]: pass

class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> Order: pass
    @abstractmethod
    def get_by_user(self, user_id: int) -> List[Order]: pass