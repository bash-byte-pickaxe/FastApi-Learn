from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,String,Boolean

Base = declarative_base()

class todo(Base):
    __tablename__ = "todo"
    title  = Column(String,primary_key=True,index=True)
    completed = Column(Boolean)
    
