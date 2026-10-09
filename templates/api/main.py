"""Каркас API-сервиса (FastAPI + uvicorn). Стартуй отсюда."""

import os
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Здесь: подключение БД, прогрев кеша
    yield
    # Здесь: корректное закрытие


app = FastAPI(title="My API", lifespan=lifespan)


class ItemIn(BaseModel):
    name: str
    value: int


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/items/{item_id}")
async def get_item(item_id: int):
    raise HTTPException(status_code=404, detail="not found")


@app.post("/items")
async def create_item(item: ItemIn):
    return {"created": item.model_dump()}


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=int(os.environ.get("PORT", "8000")))
