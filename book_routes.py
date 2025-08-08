#book-releated routes
from fastapi import APIRouter,HTTPException
from models import Book
from database import books

router = APIRouter()
#create obj of APIROUTER()
#get all books
@router.get("/books")
def get_books():
    return books

#get book by ID
@router.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"]== book_id:
            return book
    raise HTTPException(status_code=404, detail="Book is not found")

#create a book
@router.post("/books",status_code=201)
def create_book(book: Book):
    for existing in books:
        if existing["id"] == book.id:
            raise HTTPException(status_code=400,detail="Book with this ID already exists")
        books.append(book.dict())
    return book

#upadate a book
@router.put("/books/{book_id}")
def update_book(book_id: int, updated_book: Book):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            books[index] = update_book.dict()
            return update_book

#delete
@router.delete("/books{book_id}",status_code=204)
def delete_book(book_id: int):
    for index,book in  enumerate(books):
        if book["id"]==book_id:
            del book[index]
            return
        raise HTTPException(status_code=404,detail="Book not Found")