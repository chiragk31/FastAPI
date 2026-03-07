
from fastapi import FastAPI,Depends,HTTPException,status,APIRouter
from .. import models,schemas,oauth2
from ..database import engine,get_db
from sqlalchemy.orm import Session
from typing import List,Optional


router=APIRouter(
    tags=['Posts2']
)



#retrieving the post

@router.get("/posts2",response_model=List[schemas.PostResponse])
def get_post(db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    posts=db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()  #query to fetch
    return posts

@router.get("/posts2/myposts",response_model=List[schemas.PostResponse])
def get_post_mypost(db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user)):
    posts=db.query(models.Post).filter(models.Post.owner_id==curr_user.id).all()  #query to fetch
    return posts



@router.get("/posts2/{id}")
def get_post_by_id(id:int,db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user)):
    #filter===where of sql
    posts=db.query(models.Post).filter(models.Post.id==id).first()
    #print(posts) to get the sql query
    if not posts:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id:{id} is not found")


    return {"data":posts}



#new_post=models.Post(title=post.title,content=post.content,published=post.published)

@router.post("/posts2",response_model=schemas.PostResponse)
def create_post(post:schemas.Post,db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user)):
    id=curr_user.id
    
    new_post=models.Post(owner_id=id,**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.delete("/posts2/{id}")
def del_post(id:int,db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user)):
    post=db.query(models.Post).filter(models.Post.id==id).first()

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id:{id} is not found")
    if post.owner_id!=curr_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not authorized to perform requested actions")
    db.delete(post)
    db.commit()

    return{"message":"post deleted"}

@router.put("/posts2/{id}")
def update_post(post:schemas.Post,id:int,db:Session=Depends(get_db),curr_user:int = Depends(oauth2.get_current_user)):
    posts=db.query(models.Post).filter(models.Post.id==id)
    if not posts.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post does not exist")
    if posts.first().owner_id!=curr_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not authorized to perform requested actions")
    posts.update(post.dict(),synchronize_session=False)
    db.commit()
    return{"message":"updated post","data":posts.first()}