from fastapi import APIRouter
from app.services import todo_service

router = APIRouter()

@router.get("/")
def get_all_todos():
    return todo_service.get_todos()


@router.get("/{todo_id}")
def get_todo_by_id(todo_id: int):
    return todo_service.get_todo(todo_id)

