from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends
from models import Todo, TodoCreate
from sqlmodel import Session, select
from database import create_db_and_tables, get_session

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

# Create new todo list
 
@app.post("/todos")
def create_todo(new: TodoCreate, session: Session = Depends(get_session)):
    todo = Todo(title = new.title, completed= new.completed)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

# all todo list

@app.get("/todos")
def get_all_todos(session: Session = Depends(get_session)):
    statement = select(Todo)               # "give me rows from the Todo table"
    results = session.exec(statement)      # the session asks the database
    todos = results.all()                  # turn the answer into a list
    return todos

# todo by id
@app.get("/todos/{id}")
def get_todo_id(id: int, session: Session = Depends(get_session)):
    todo = session.get(Todo, id)
    if todo is None:
        raise HTTPException (status_code=404, detail= "No Todo List exist for this id !!!")
    return todo
    
# update todo
@app.patch("/todos/{id}")
def update_todo(id:int,change: TodoCreate, session: Session = Depends(get_session)):
    todo = session.get(Todo, id)
    if todo is None:
        raise HTTPException (status_code=404, detail= "No Todo List exist for this id !!!")
    todo.title = change.title
    todo.completed= change.completed
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

# delete todo
@app.delete("/todos/{id}")
def delete_todo(id:int, session: Session = Depends(get_session)):
    todo = session.get(Todo, id)
    if todo is None:
        raise HTTPException (status_code=404, detail= "No Todo List exist for this id !!!")
    session.delete(todo)
    session.commit()
    return {"message": "The todo list is successfully deleted !!!"}
    