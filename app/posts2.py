
from fastapi import FastAPI,Depends,HTTPException,status
from . import models,schemas
from .database import engine,get_db
from sqlalchemy.orm import Session
from typing import List

app=FastAPI()

models.Base.metadata.create_all(bind=engine)



#retrieving the post

@app.get("/posts2",response_model=List[schemas.PostResponse])
def get_post(db:Session=Depends(get_db)):
    posts=db.query(models.Post).all()  #query to fetch
    return posts

@app.get("/posts2/{id}")
def get_post_by_id(id:int,db:Session=Depends(get_db)):
    #filter===where of sql
    posts=db.query(models.Post).filter(models.Post.id==id).first()
    #print(posts) to get the sql query
    if not posts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id:{id} is not found")


    return {"data":posts}



@app.post("/posts2",response_model=schemas.PostResponse)
def create_post(post:schemas.Post,db:Session=Depends(get_db)):
    #new_post=models.Post(title=post.title,content=post.content,published=post.published)
    new_post=models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@app.delete("/posts2/{id}")
def del_post(id:int,db:Session=Depends(get_db)):
    post=db.query(models.Post).filter(models.Post.id==id)

    if post.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id:{id} is not found")
        
    post.delete(synchronize_session=False)
    db.commit()

    return{"message":"post deleted"}

@app.put("/posts2/{id}")
def update_post(post:schemas.Post,id:int,db:Session=Depends(get_db)):
    posts=db.query(models.Post).filter(models.Post.id==id)
    if posts.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post does not exist")
    posts.update(post.dict(),synchronize_session=False)
    db.commit()
    return{"message":"updated post","data":posts.first()}