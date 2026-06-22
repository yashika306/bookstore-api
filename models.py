from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    price: float

class Book(BookCreate):
    id: int