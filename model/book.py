from dbconn import Base
from sqlalchemy import String, Integer, Column, Float
class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    isbn = Column(String(10), nullable=False, unique=True)
    name = Column(String(50))
    author = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
