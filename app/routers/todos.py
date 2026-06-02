from fastapi import APIRouter, status
from app.services import todo_service
from app.schemas.todo import Todo, TodoCreate, TodoUpdate

router = APIRouter()


@router.get("/", response_model=list[Todo])
def get_all_todos():
    return todo_service.get_todos()


@router.get("/{todo_id}", response_model=Todo)
def get_todo_by_id(todo_id: int):
    return todo_service.get_todo(todo_id)


@router.post("/", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    return todo_service.create_todo(todo)


@router.delete("/{todo_id}")
def delete_todo(todo_id: int):
    return todo_service.delete_todo(todo_id)


@router.put("/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo: TodoUpdate):
    return todo_service.update_todo(todo_id, todo)