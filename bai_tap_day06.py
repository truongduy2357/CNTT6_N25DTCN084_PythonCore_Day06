from fastapi import FastAPI, status, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

books_db = [
    {
        "id": 1,
        "title": "Dế Mèn Phiêu Lưu Ký",
        "author": "Tô Hoài",
        "price": 45000,
        "pages": 200
    }
]
book_id_counter = 2

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    global book_id_counter
    new_book = {
        "id": book_id_counter,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "pages": book.pages
    }
    books_db.append(new_book)
    book_id_counter += 1
    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content=new_book
    )

@app.get("/books/{id}", response_model=BookResponse)
def get_book(id: int):
    for book in books_db:
        if book["id"] == id:
            return JSONResponse(
                status_code=status.HTTP_200_OK,
                content=book
            )
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book not found"
    )
