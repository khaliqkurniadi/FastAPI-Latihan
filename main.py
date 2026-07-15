from fastapi import FastAPI
from pydantic import BaseModel

# Membuat aplikasi FastAPI
app = FastAPI(
    title="Latihan FastAPI",
    version="1.0.0"
)

# ==========================
# 1. Endpoint Sederhana
# ==========================
@app.get("/")
def home():
    return {
        "message": "Hello FastAPI"
    }

# ==========================
# 2. Path Parameter
# ==========================
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id
    }

# ==========================
# 3. Query Parameter
# ==========================
@app.get("/search")
def search(keyword: str, limit: int = 10):
    return {
        "keyword": keyword,
        "limit": limit
    }

# ==========================
# 4. Request Body
# ==========================
class Book(BaseModel):
    title: str
    author: str
    price: int

@app.post("/books")
def create_book(book: Book):
    return {
        "message": "Book created successfully",
        "data": book.model_dump()
    }

# ==========================
# 5. About
# ==========================
@app.get("/about")
def about():
    return {
        "application": "FastAPI Learning",
        "version": "1.0.0"
    }

# ==========================
# 6. Book dengan Stock
# ==========================
class BookStock(BaseModel):
    title: str
    author: str
    price: int
    stock: int

@app.post("/books/stock")
def create_book_stock(book: BookStock):
    return {
        "message": "Book created successfully",
        "data": book.model_dump()
    }

# ==========================
# 7. Product
# ==========================
@app.get("/products/{product_id}")
def get_product(product_id: int):
    return {
        "product_id": product_id
    }

@app.get("/products/search")
def search_product(keyword: str):
    return {
        "keyword": keyword
    }