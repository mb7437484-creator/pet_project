from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

book = "" # Где храним


class Book(BaseModel):  # Что ожидаем получить
    book: str # Какое поле ожидаем


@app.get("/favorite-book")
def get_favorite_book():
    return f"Любимая книга: {book}"


@app.post("/add_book")
def add_book(data: Book): # Что получили
    global book
    book = data.book # Сохраняем полученное значение в глобальную переменную
    return {"message": "Книга добавлена"}

