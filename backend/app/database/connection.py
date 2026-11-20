#creating database to store users and movies in the system

#importing the necessary libraries
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv
import os

load_dotenv()


#creating the databse url
DATABASE_URL = os.environ.get("DATABASE_URL")
engine = create_engine(
    DATABASE_URL,
    #connect_args={"check_same_thread" : False}
)
Base = declarative_base()

#creating database sessions
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

#creating a database class
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
