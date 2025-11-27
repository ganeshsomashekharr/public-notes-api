from pydantic import BaseModel
from typing import Optional

class Note(BaseModel):
    title: str
    content: str
    owner_id: str

class User(BaseModel):
    username: str
    password: str
