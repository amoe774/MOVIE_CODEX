from fastapi import FastAPI,HTTPException,Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database.models import User
from app.database.connection import Base,engine,get_db

#importing movie routers
from app.routers import movies
from app.routers import users
from app.routers import auth

#importing dependency to protect user in the system
from app.dependencies.dependency import get_current_user
from app.dependencies.dependency import require_admin

#creating an instance of fastapi
app = FastAPI(
    title="movieAI",
    description="a sophisticated movie streaming app",
    version="v1.0.0"
)
#binding all metadata
Base.metadata.create_all(bind=engine)

#react frontend configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

#register movie routers
app.include_router(movies.router)

#register user routers
app.include_router(users.router)

#include authentication rputers
app.include_router(auth.router)


#creating a simple home message
@app.get("/")
async def Home():
    return{
        "message": "backend server is running now!!"
    }

#protecting user end point
@app.get("/users/me")
async def my_profile(current_user: User = Depends(get_current_user)):
    return{
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }

#creating admin dashboard
@app.get("/admin/dashboard")
async def admin_dashboard(admin: User = Depends(require_admin)):

    return{
        "message " : "Welcome Back Admin",
        "admin": admin.username
    }