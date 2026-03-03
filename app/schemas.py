from pydantic import BaseModel,EmailStr
from datetime import datetime   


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
        orm_mode=True



class Users(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    
    email:EmailStr
    id:int
    created_at:datetime