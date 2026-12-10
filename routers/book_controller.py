from fastapi import APIRouter, status
router = APIRouter(prefix="/books", tags=["books"])
from service.book_service import BookService
from schema import CreateBook, ResponseBook, UpdateBook

@router.post("/books/addBook",status_code=status.HTTP_201_CREATED)
def addBook(book: CreateBook):
    service = BookService()
    return service.addBook(book)

@router.patch("/books/{isbn}/updateBook",status_code=status.HTTP_200_OK)
def updateBook(isbn: str, book: UpdateBook):
    service = BookService()
    return service.updateBook(isbn, book)

@router.get("/books/{isbn}/getBooKByISBN")
def getBookByISBN(isbn: str):
    service = BookService()
    return service.getBookByISBN(isbn)

@router.get("/books/getAllBooks",status_code=status.HTTP_200_OK)
def getAllBooks():
    service = BookService()
    return service.getAllBooks()

@router.delete("/books/{isbn}/deleteBYISBN",status_code=status.HTTP_204_NO_CONTENT)
def deleteBook(isbn: str):
    service = BookService()
    return service.deleteBook(isbn)
