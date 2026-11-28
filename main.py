from fastapi import FastAPI, Depends
from config import SessionLocal, engine
import database_models
from database_models import todo
from base_model import todo_model
from sqlalchemy.orm import session

database_models.Base.metadata.create_all(bind = engine)
app = FastAPI()

def get_db():
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

        

@app.post("/create_todo")
def create_todo(todos : todo_model,db:session =  Depends(get_db)):
    new_todo = todo(title = todos.title,completed = todos.completed)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)


