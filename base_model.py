from pydantic import BaseModel

class todo_model(BaseModel):
    title : str
    completed : bool