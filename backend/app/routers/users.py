#creating user in the system
from fastapi import APIRouter, HTTPException,Depends
from sqlalchemy.orm import Session

from app.database.models import User
from app.database.connection import get_db
from app.schemas.user import UpdateResponse,UserRegister,UserResponse
from app.core.security import hash_password
from app.dependencies.dependency import require_admin

#creating a router to add CRUD operations
router = APIRouter(
    prefix="/users",
    tags=["users"]
)

#creating a post endpoint to create new user to the system
@router.post("/register", response_model= UserResponse)
async def create_user(user: UserRegister, db: Session =Depends(get_db)):

    #check if user email exists
    email_exists = db.query(User).filter(User.email == user.email).first()

    if email_exists:
        raise HTTPException(status_code=400, detail="email already exist in the system!!")

    #checking if username is already in the system
    username_exists = db.query(User).filter(User.username == user.username).first()

    if username_exists:
         raise HTTPException(status_code=400, detail="username already exist in the system!!")
        


    #hashing user password
    hashed = hash_password(user.password)
    new_user = User(
        name = user.name,
        username = user.username,
        email = user.email,
        hashed_password = hashed
    )

    #adding user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

#getting all users in the system
@router.get("/all", response_model=list[UserResponse])
async def get_all_users(db: Session =Depends(get_db), admin: User = Depends(require_admin)):
    users = db.query(User).all()

    return users

#searching user by id
@router.get("/search_user{uder_id}", response_model=UserResponse)
async def search_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="user not found!!")

    return user
    
#updating user by id
@router.patch("/update_user{user_id}", response_model=UpdateResponse)

async def update_user(user_id:int, updated: UpdateResponse, db:Session= Depends(get_db), admin: User =Depends(require_admin)):

    #queryign the database
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="user not found!!")

    update = updated.model_dump(exclude_unset=True)

    for key, value in update.items():
        setattr(user,key,value)
    db.commit()
    db.refresh(user)

    return user
     
#deleting user by id
@router.delete("/delete_user{user_id}")
async def delete_user(user_id: int , db:Session =Depends(get_db), admin: User = Depends(require_admin)):
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(status_code=404, detail="user not found!!")
    db.delete(user)
    db.commit()
    

    return{
        "message" : f"user with id: {user_id} & name:\" {user.name}\" deleted from the system⛔❌"
    }