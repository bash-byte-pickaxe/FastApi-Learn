from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,INTEGER,String,Float

Base = declarative_base()

class todo(Base):
    __tablename__ = "todo"
    pro_id = Column(INTEGER,primary_key=True,index=True)
    pro_name = Column(String)
    pro_price = Column(Float)
    
