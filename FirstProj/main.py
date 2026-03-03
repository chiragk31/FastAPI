
from fastapi import FastAPI
from pydantic import BaseModel
from random import randrange


app=FastAPI()

class User(BaseModel):
    
    name:str
    email:str
    age:int
    city:str
    preferdLanguage:str
    username:str
    password:str


all_user=[{"id":123,"name":"Chirag","email":"xyz@abc.com","age":20,"city":"thane","preferedLanguage":"English","username":"chiragk31","password":"password"},{"id":234,"name":"ChiragBlue","email":"blue@abc.com","age":21,"city":"mumbai","preferedLanguage":"Hibru","username":"chiragkblue31","password":"password"}]


def get_user_by_id(id):
    for u in all_user:
        if u['id']==id:
            return u

@app.get("/users")
async def get_user():
    print(all_user)
    return {"message":"success"}

@app.post("/users")
async def new_users(user:User):
    new_user_data=user.dict()
    new_user_data['id']=randrange(1,100000)
    all_user.append(new_user_data)
    print(all_user)
    return {"data":new_user_data}


@app.get("/user/{id}")
async def get_single_user(id:int):
    user=get_user_by_id(id)
    print(user)

    return {"post":user}
