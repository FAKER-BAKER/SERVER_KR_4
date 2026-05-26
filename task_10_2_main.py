from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, constr, conint
from typing import Optional

api = FastAPI(title="Book Validation API")

class BookData(BaseModel):
    title: str
    pages: conint(gt=10)
    isbn: str
    year: conint(gt=1900, lt=2026)
    author: Optional[str] = 'Unknown'

@api.exception_handler(RequestValidationError)
async def custom_validation_handler(request: Request, exc: RequestValidationError):
    error_list = []
    for error in exc.errors():
        error_list.append({
            "field_name": " -> ".join(map(str, error.get("loc", []))),
            "description": error.get("msg")
        })
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "error_message": "Book validation failed",
            "details": error_list
        },
    )

@api.post("/books/")
async def create_book(book: BookData):
    return {"status": "Book created successfully", "book_info": book}