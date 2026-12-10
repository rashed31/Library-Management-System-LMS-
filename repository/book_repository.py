from schema import CreateBook, UpdateBook, ResponseBook
from dbconn import session
from model.book import Book

class BookRepository:
    def __init__(self):
        self.connection = session()

    def addBook(self, book: Book):
        self.connection.add(book)
        self.connection.flush()
        model = self.connection.refresh(book)
        self.connection.commit()
        return model

    def updateBook(self,isbn: str, book_dic: dict):
        book = self.connection.query(Book).filter(Book.isbn == isbn).first()
        if book is None:
            return
        for key, value in book_dic.items():
            setattr(book, key, value)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    def getBookByISBN(self, isbn: str):
        return self.connection.query(Book).filter(Book.isbn == isbn).first()

    def getAllBooks(self):
        return self.connection.query(Book).all()

    def deleteBook(self, isbn: str):
        book = self.connection.query(Book).filter(Book.isbn == isbn).first()
        if book:
            self.connection.delete(book)
            self.connection.commit()
            return book
