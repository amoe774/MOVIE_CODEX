#creating access tokens and hashing user passwords
import os
from pwdlib import PasswordHash
from datetime import datetime, timedelta,timezone
import jwt
from dotenv import load_dotenv
from jwt.exceptions import InvalidTokenError

load_dotenv()

#creating instance of password hash
password_hash = PasswordHash.recommended()

SECRET_KEY = os.environ.get("SECRET_KEY")

#verifying secret key before starting API
if not SECRET_KEY:
    raise RuntimeError("please set secret key before starting the api!!")

ALGORITHM = os.environ.get("ALGORITHM")
ACCESS_TOKEN_MIN = 30

#hashing and verifying user credentials
def hash_password(password) -> str:
    return password_hash.hash(password)

def verify_password(plain_password,hashed_password) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )

#creating access and decoding access token
def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(
        timezone.utc
    ) + timedelta(minutes=ACCESS_TOKEN_MIN)

    to_encode.update({
        "exp" : expire,
        "iat": datetime.now(timezone.utc)
    })

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return token

def decode_access_token(token: str) -> str:
    try:
        payload = jwt.decode(
                token,
                SECRET_KEY,
                algorithms=[ALGORITHM]
            )
        user_id = payload.get("sub")

        if user_id is None:
            return None

        return int(user_id)
    except (InvalidTokenError,ValueError,TypeError):
        return None
    
        
           
        
        
        
