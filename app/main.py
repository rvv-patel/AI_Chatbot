from typing import Optional
from fastapi import FastAPI
from app.services.json_search import load_questions
from app.api.chat import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def home():
    return {"message": "Welcome to the Python Chatbot API!"}

