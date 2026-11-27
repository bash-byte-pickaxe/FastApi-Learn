from fastapi import FastAPI
from config import Session, engine
import database_models

database_models.Base.metadata.create_all(bind = engine)
app = FastAPI()

@app.get("/home")
def home(name:str):
    db = Session()

    return {
        "message" : "fetched successfully",
        "data" :{
            "Name" : "wekcome"
        }
    }