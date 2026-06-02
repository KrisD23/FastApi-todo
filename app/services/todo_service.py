from fastapi import HTTPException, status

from app.data.todos import todos
from app.schemas.todo import TodoCreate, TodoUpdate


def get_todos():
    return todos


def get_todo(id: int):
    for todo in todos:
        if todo["id"] == id:
            return todo

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")


def create_todo(todo: TodoCreate):
    new_todo = {
        "id": len(todos) + 1,
        "title": todo.title,
        "completed": todo.completed,
    }
    todos.append(new_todo)
    return new_todo


def update_todo(id: int, todo: TodoUpdate):
    for index, t in enumerate(todos):
        if t["id"] == id:
            updated_todo = {
                "id": t["id"],
                "title": todo.title if todo.title is not None else t["title"],
                "completed": todo.completed if todo.completed is not None else t["completed"],
            }
            todos[index] = updated_todo
            return updated_todo

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")


def delete_todo(id: int):
    for index, todo in enumerate(todos):
        if todo["id"] == id:
            del todos[index]
            return True

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

