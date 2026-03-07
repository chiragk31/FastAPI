from pydantic import BaseModel,EmailStr
from datetime import datetime   
from typing import Optional



class PostBase(BaseModel):
    title:str
    content:str
    published:bool=True



class Post(PostBase):
    pass


#Response
class PostResponse(PostBase):
    id:int
    created_at:datetime
    class Config:
        from_attributes=True



class Users(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    
    email:EmailStr
    id:int
    created_at:datetime


class UserAuth(BaseModel):
    email:EmailStr
    password:str


class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[str]=None