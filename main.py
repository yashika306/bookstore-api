from fastapi import FastAPI, Depends, HTTPException
from typing import List
import sqlite3
from database import get_db, init_db
from models import Book, BookCreate

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

@app.get("/books", response_model=List[Book])
def get_books(
    author: str = None,
    min_price: float = None,
    max_price: float = None,
    db: sqlite3.Connection = Depends(get_db)
):
    cursor = db.cursor()
    query = "SELECT * FROM books WHERE 1=1"
    params = []

    if author:
        query += " AND author LIKE ?"
        params.append(f"%{author}%")

    if min_price is not None:
        query += " AND price >= ?"
        params.append(min_price)

    if max_price is not None:
        query += " AND price <= ?"
        params.append(max_price)

    cursor.execute(query, params)
    rows = cursor.fetchall()
    return [dict(row) for row in rows]

@app.get("/books/{book_id}", response_model=Book)
def get_bookwithid(book_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return dict(row)

@app.post("/books", response_model=Book)
def add_book(book: BookCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, price) VALUES (?, ?, ?)",
        (book.title, book.author, book.price)
    )
    db.commit()
    return {"id": cursor.lastrowid, **book.dict()}

@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute(
        "UPDATE books SET title=?, author=?, price=? WHERE id=?",
        (book.title, book.author, book.price, book_id)
    )
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"id": book_id, **book.dict()}

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("DELETE FROM books WHERE id=?", (book_id,))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted"}