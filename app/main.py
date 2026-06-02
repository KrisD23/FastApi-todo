from fastapi import FastAPI
from app.routersgi import todos

app = FastAPI()


app.include_router(
    todos.router,
    prefix="/todos",
    tags=["Todos"]
)

