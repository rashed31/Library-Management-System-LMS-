from pydantic import BaseModel
from typing import Optional

class CreateBook(BaseModel):
    isbn:str
    name: str
    author: str
    price: float
    quantity: int

class ResponseBook(CreateBook):
    id: int
    class Config:
        from_attributes = True

class UpdateBook(BaseModel):
    name: Optional[str]
    author: Optional[str]
    price: Optional[float]
    quantity: Optional[int]