from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

web_app = FastAPI(title="Custom Exceptions Demo")

class ErrorResponse(BaseModel):
    error_category: str
    detail: str

class ValidationError(Exception):
    def __init__(self, msg: str):
        self.msg = msg

class NotFoundError(Exception):
    def __init__(self, msg: str):
        self.msg = msg

@web_app.exception_handler(ValidationError)
async def handle_validation_error(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=400,
        content=ErrorResponse(error_category="Validation Failed", detail=exc.msg).model_dump()
    )

@web_app.exception_handler(NotFoundError)
async def handle_not_found_error(request: Request, exc: NotFoundError):
    return JSONResponse(
        status_code=404,
        content=ErrorResponse(error_category="Resource Missing", detail=exc.msg).model_dump()
    )

@web_app.get("/validate")
async def check_condition(passed: bool = False):
    if not passed:
        raise ValidationError("Validation failed. Set passed=true to succeed.")
    return {"status": "Validated successfully!"}

@web_app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id != 1:
        raise NotFoundError(f"Item with ID {item_id} does not exist.")
    return {"status": "Item found!", "data": {"id": 1, "name": "Sample Item"}}