from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Simple Calculator API")


class Numbers(BaseModel):
    a: float
    b: float


@app.post("/add")
def add(data: Numbers):
    return {"operation": "add", "a": data.a, "b": data.b, "result": data.a + data.b}


@app.post("/subtract")
def subtract(data: Numbers):
    return {"operation": "subtract", "a": data.a, "b": data.b, "result": data.a - data.b}


@app.post("/multiply")
def multiply(data: Numbers):
    return {"operation": "multiply", "a": data.a, "b": data.b, "result": data.a * data.b}


@app.post("/divide")
def divide(data: Numbers):
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"operation": "divide", "a": data.a, "b": data.b, "result": data.a / data.b}