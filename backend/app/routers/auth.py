#implementing user login
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import status,APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session


from app.database.connection import get_db
from app.core.security import verify_password,create_access_token
from app.database.models import User
from app.schemas.user import Token


#implementing router
router = APIRouter(
    prefix="/login",
    tags=["login"]
)

#implementing user login using post endpoint
@router.post("/auth", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    #find user by email
    user = db.query(User).filter(User.username == form_data.username).first()

    #raising error if its not user or credentials are wrong
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail= "Invalid credentials!!"
        )
    if not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials!!"
        )
    #generate JWT token if user is real
    access_token = create_access_token(data= {"sub" : str(user.id)})

    return{
        "access_token" : access_token,
        "token_type": "bearer"
    }

