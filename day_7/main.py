from database import todos_db
from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel

app = FastAPI()

class TodoCreate(BaseModel):
    title : str
    completed : bool = False

@app.post("/todos", status_code = status.HTTP_201_CREATED)
def todo_create(new : TodoCreate):
    new_id = len(todos_db) + 1
    todos_db[new_id] = {"new id" : new_id , "title" : new.title, "completed" : new.completed }
    return todos_db[new_id]

@app.get("/todos")
def get_all(completed : bool | None = None):
    if completed is None:
        return todos_db
    filter = [todo for todo in todos_db.values() if todo["completed"] == completed] 
    return filter   

@app.get("/todos/{todos_id}")
def todo_id(todos_id : int):
    if todos_id not in todos_db:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = f"todo with id {todos_id} does not exist"
        )
    return todos_db[todos_id]

@app.put("/todos/{todos_id}")
def todo_update(todos_id : int, updated_todo : TodoCreate):
    if todos_id not in todos_db:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = f"todo with id {todos_id} does not exist"
        )
    todos_db[todos_id] = {
        "id": todos_id,
        "title": updated_todo.title,
        "completed": updated_todo.completed,
    }
    return {"Message" : f"todo_id = {todos_id} title = {updated_todo.title} is successfully updated " , "updated_data" : todos_db[todos_id]}


@app.delete("/todos/{todos_id}")
def deleted(todos_id : int):
    if todos_id not in todos_db:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = f"todo with id {todos_id} does not exist"
        )
    del todos_db[todos_id]
    return {"Message" : f"todo_id = {todos_id} is successfully delete" }