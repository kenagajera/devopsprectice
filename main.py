
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


# Model
class Book(BaseModel):
    isbn: str
    title: str
    author: str
    copies: int = Field(ge=0)


# Temporary Database
books = []


# 1. POST - Add Book
@app.post("/books")
def add_book(book: Book):

    for b in books:
        if b["isbn"] == book.isbn:
            raise HTTPException(status_code=400, detail="ISBN already exists")

    data = {
        "isbn": book.isbn,
        "title": book.title,
        "author": book.author,
        "copies": book.copies
    }

    books.append(data)

    return {"message": "Book added successfully", "data": data}


# 2. GET - Read All Books
@app.get("/books")
def get_books():
    return books


# 3. GET - Read Book By ISBN
@app.get("/books/{isbn}")
def get_book_by_isbn(isbn: str):

    for b in books:
        if b["isbn"] == isbn:
            return b

    raise HTTPException(status_code=404, detail="Book not found")


# 4. PATCH - Borrow Book
@app.patch("/book/{isbn}/borrow")
def borrow_book(isbn: str):

    for b in books:
        if b["isbn"] == isbn:

            if b["copies"] == 0:
                raise HTTPException(status_code=409, detail="No copies available")

            b["copies"] -= 1

            return {"message": "Book borrowed successfully", "data": b}

    raise HTTPException(status_code=404, detail="Book not found")


# 5. PUT - Update Book
@app.put("/books/{isbn}")
def update_book(isbn: str, book: Book):

    for b in books:
        if b["isbn"] == isbn:

            # ISBN cannot be changed to another existing ISBN
            for existing in books:
                if existing["isbn"] == book.isbn and existing["isbn"] != isbn:
                    raise HTTPException(status_code=400, detail="ISBN already exists")

            b["isbn"] = book.isbn
            b["title"] = book.title
            b["author"] = book.author
            b["copies"] = book.copies

            return {"message": "Book updated successfully", "data": b}

    raise HTTPException(status_code=404, detail="Book not found")


# 6. DELETE - Delete Book
@app.delete("/books/{isbn}")
def delete_book(isbn: str):

    for b in books:
        if b["isbn"] == isbn:

            books.remove(b)

            return {"message": "Book deleted successfully"}

    raise HTTPException(status_code=404, detail="Book not found")


