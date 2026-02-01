from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: Optional[int] = None
    nombre: str
    email: str

class Order(BaseModel):
    id: Optional[int] = None
    user_id: int
    producto: str
    cantidad: int