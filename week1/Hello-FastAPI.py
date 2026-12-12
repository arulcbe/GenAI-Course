from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Hello FastAPI")

@app.get("/")
async def read_root():
    return {"Hello, FastAPI World"}