from sqlalchemy import Column , String, Integer,ForeignKey,Text
from app.database import Base

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50), index=True)
    content = Column(Text)
    owner_id =Column(Integer,ForeignKey("users.id"))

class User(Base):
    __tablename__ ="users"

    id=Column(Integer,primary_key=True,index=True)
    username = Column(String(40),unique=True,index=True)
    hashed_pass = Column(String(60))