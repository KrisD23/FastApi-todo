from fastapi import APIRouter
from app.services import todo_service

router = APIRouter()

@router.get("/todos")
def get_all_todos():
    return todo_service.get_todos()




