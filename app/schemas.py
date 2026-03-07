from pydantic import BaseModel,EmailStr
from datetime import datetime   
from typing import Optional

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
    owner_id: int
    owner: UserResponse
    class Config:
        from_attributes=True


class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[str]=None