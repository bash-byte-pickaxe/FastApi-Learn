from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:Howl@Localhost:5432/ToDo"
engine = create_engine(db_url)
Session = sessionmaker(autoflush = False, bind = engine)