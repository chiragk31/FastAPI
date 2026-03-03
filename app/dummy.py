from fastapi import FastAPI,Response,HTTPException,status
from pydantic import BaseModel
from random import randrange
app=FastAPI()

class post(BaseModel):
    title: str
    content: str


my_posts=[{"title":"New Title","content":"This is content","id":1},{"title":"New Title 2","content":"This is content 2","id":2}]

def find_post(id : int):
    for p in my_posts:
        if p['id']==id:
            return p
       
def get_post_index(id:int):
    for i,p in enumerate(my_posts):
        if p['id']==id:
            return i


@app.get("/")
def home():
    return {"message":"Home"}

@app.get("/posts")
def get_posts():
    print(my_posts)
    return {"data":my_posts}

@app.get("/posts/{id}",status_code=status.HTTP_302_FOUND)
def get_post_by_id(id:int):
    post=find_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT,detail=f"post with {id} not found")
    print(post)
    return {"data":post}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(post:post):
    new_post=post.dict()
    new_post['id']=randrange(0,10000)
    my_posts.append(new_post)

    return {"message":"post created"}

@app.put("/posts/{id}")
def update_post(id:int,post:post):
    post_index=get_post_index(id)
    if post_index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post not find with id: {id}")
    post_dict=post.dict()
    post_dict['id']=id
    my_posts[post_index]=post_dict

    return {"message":"post updated"}


@app.delete("/posts/{id}",status_code=status.HTTP_202_ACCEPTED)
def delete_post(id:int):
    del_post=get_post_index(id)
    my_posts.pop(del_post)
    return {"message":f"post with id: {id} deleted!!"}



