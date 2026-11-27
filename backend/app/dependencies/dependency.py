
#connecting JWT authentication to sqlAlchemy
from fastapi import Depends,HTTPException,status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

from app.database.connection import get_db
from app.database.models import User
from app.core.security import decode_access_token


#creating auth2sheme
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login/auth"
)

#function to get current user
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user_id = decode_access_token(token)

    if user_id is None:
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW.Authenticated" : "Bearer"}
        )
    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail= "User not found!!"
        )
    return user


#admin only permissions
def require_admin(current_user: User = Depends(get_current_user)):

    if current_user.role != "admin":
        
        raise HTTPException(
            status_code= 403,
            detail= " Request denied!!! Reason => user not authorized"
        )
    return current_user


#require roles function checker
def required_roles(*roles):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in roles:
            raise HTTPException(
                status_code= 403,
                detail= "authorised permissions required to proceed!!"
            )

        return current_user
    return role_checker

