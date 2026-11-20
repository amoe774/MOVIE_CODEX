#creatinng pydantic models for users to register
from pydantic import BaseModel,EmailStr,ConfigDict,Field


#creating user details
class UserRegister(BaseModel):
    name: str
    username: str = Field(min_length=5, max_length=20)
    email: EmailStr
    password: str =Field(min_length=8, max_length=30)

#updating user in the system
class UpdateResponse(BaseModel):
    name: str | None =None
    username: str | None = None
    email: EmailStr | None = None
    password: str |None = None

#user response class
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str 

    model_config = ConfigDict(
        from_attributes=True
    )

#creating token class
class Token(BaseModel):
    access_token: str
    token_type: str

class tokenData(BaseModel):
    user_id: int
