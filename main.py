from fastapi import FastAPI
from dbconn import Base, engine
from model.book import Book
from routers.book_controller import router

Base.metadata.create_all(engine)
app = FastAPI(title="Book API")
app.include_router(router)