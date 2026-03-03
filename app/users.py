
from fastapi import APIRouter,Depends,HTTPException,status
from .database import get_db
from sqlalchemy.orm import Session
from . import models,schemas
from passlib.context import CryptContext
from typing import List


pwd_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

router=APIRouter()

@router.get("/users",response_model=List[schemas.UserResponse],status_code=status.HTTP_200_OK)
def get_users(db:Session=Depends(get_db)):
    users=db.query(models.Users).all()
    return users

@router.post("/users",response_model=schemas.UserResponse,status_code=status.HTTP_201_CREATED)
def create_user(user:schemas.Users,db:Session=Depends(get_db)):
    email=user.email
    db_mail=db.query(models.Users).filter(models.Users.email==email)
    if db_mail.first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user with {email} already exist please choose another email")
    else:
        hash_pass=pwd_context.hash(user.password)
        user.password=hash_pass
        new_user=models.Users(**user.dict())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    return new_user

@router.get("/users/{id}",response_model=schemas.UserResponse)
def get_user_by_id(id:int,db:Session=Depends(get_db)):
    user=db.query(models.Users).filter(models.Users.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with id {id} does not exist")
    return user


@router.delete("/users/{id}")
def del_post(id:int,db:Session=Depends(get_db)):
    del_user_id=db.query(models.Users).filter(models.Users.id==id)

    if del_user_id.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id:{id} does not exist")


    del_user_id.delete(synchronize_session=False)
    db.commit()
    return {"Message":"Deleted Successfully"}


@router.put("/users/{id}",response_model=schemas.UserResponse)
def update_user(user:schemas.Users,id:int,db:Session=Depends(get_db)):
    user_up=db.query(models.Users).filter(models.Users.id==id)
    if not user_up.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with id:{id} does not exist")
    
    user_up.update(user.dict(),synchronize_session=False)
    
    db.commit()
   
    return user_up.first()
    
