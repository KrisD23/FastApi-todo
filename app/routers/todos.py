from fastapi import APIRouter
from app.services import todo_service
from app.schemas import todo

router = APIRouter()

@router.get("/")
def get_all_todos():
    return todo_service.get_todos()


@router.get("/{todo_id}")
def get_todo_by_id(todo_id: int):
    return todo_service.get_todo(todo_id)

@router.post("/")
def create_todo(todo: todo.TodoCreate):
    return todo_service.create_todo(todo)


@router.delete("/{todo_id}")
def delete_todo(todo_id: int):
    return todo_service.delete_todo(todo_id)

@router.put("/{todo_id}")
def update_todo(todo_id: int, todo: todo.TodoCreate):
    return todo_service.update_todo(todo_id, todo)