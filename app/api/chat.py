from fastapi import APIRouter
from app.services.json_search import search_questions

router = APIRouter()

@router.get("/search")
def search(question: str):
    result = search_questions(question)
    return result