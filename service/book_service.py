from repository.book_repository import BookRepository
from schema import CreateBook, ResponseBook, UpdateBook
from model.book import Book
class BookService:
    def __init__(self):
        self.book_repository = BookRepository()

    def addBook(self, book:CreateBook ):
        model = Book(**book.model_dump())
        self.book_repository.addBook(model)

    def updateBook(self, isbn: str, book_update: UpdateBook ):
        data = book_update.model_dump(exclude_unset=True, exclude_none=True)
        book_obj=self.book_repository.updateBook(isbn, data)
        return ResponseBook.model_validate(book_obj)

    def getBookByISBN(self, isbn: str):
        return self.book_repository.getBookByISBN(isbn)

    def getAllBooks(self):
        return self.book_repository.getAllBooks()

    def deleteBook(self, isbn: str):
        return self.book_repository.deleteBook(isbn)
