# from pydantic import BaseModel

# class Todo (BaseModel):
#     title: str
#     completed: bool


from sqlmodel import SQLModel, Field
from typing import Optional

class Todo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    completed: bool

class TodoCreate(SQLModel):
    title: str
    completed: bool
