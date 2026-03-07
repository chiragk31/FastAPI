
from . import schemas,models,database
from fastapi import Depends,status,HTTPException
from jose import JWTError,jwt
from datetime import datetime, timedelta,timezone
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY='9f8c1e9d7b6a5c4f3e2d1a0b9c8d7e6f1234567890abcdef1234567890abcd'
ALGORITHM='HS256'
EXPIRATION_TIME=30

def create_access_tooken(data:dict):
    encoded_data=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=EXPIRATION_TIME)
    encoded_data.update({"exp":expire})
    token=jwt.encode(encoded_data,SECRET_KEY,algorithm=ALGORITHM)
    return token

def verify_token(token:str,credentials_exception):
    try:
        decoded_token=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id:str=decoded_token.get("user_id")
        if id is None:
            raise credentials_exception
        token_data=schemas.TokenData(id=id)
    except JWTError:
        raise credentials_exception
    
    return token_data


def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(database.get_db)):
    credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Could not valid credentials",headers={"WWW-Authenticate":"Bearer"})
    token=verify_token(token,credentials_exception)
    user=db.query(models.Users).filter(models.Users.id==token.id).first()
    return user
