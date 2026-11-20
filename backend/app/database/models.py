#creating movie models
from sqlalchemy import Column,Integer,String,Boolean,Text
from  .connection import Base

#creating movie structure in the database
class Movie(Base):
    __tablename__ = "movies"

    id= Column(Integer,primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    release_year= Column(Integer, nullable=False, index=True)
    description= Column(Text, nullable=True)
    image = Column(String(255))
    is_downloadable = Column(Boolean, default=False, nullable=False)


#creating user class in the database
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True,index=True)
    name = Column(String(200),nullable=False,index=True)
    username = Column(String(200), unique=True, nullable=False,index=True)
    email =Column(String(200), unique=True, nullable=False,index=True)
    hashed_password = Column(String(255),nullable=False)
    role = Column(String(200), default="user", nullable=False)


