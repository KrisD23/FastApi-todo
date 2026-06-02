from app.data.todos import todos

# Get todos
def get_todos():
    return todos



# Get todos
def get_todo(id: int):
    for todo in todos:
        if todo["id"] == id:
            return todo

    return None


# create todo
def create_todo(todo: str):
    new_todo = {
        "id": len(todos) + 1,
        "title": todo,
        "completed": False
    }
    todos.append(new_todo)
    return new_todo


# update todo
def update_todo(id: int, todo: dict):
    for index, t in enumerate(todos):
        if t["id"] == id:
            todos[index].update(todo)
            return todos[index]

    return None


# delete todo
def delete_todo(id: int):
    for index, todo in enumerate(todos):
        if todo["id"] == id:
            del todos[index]
            return True

    return False

