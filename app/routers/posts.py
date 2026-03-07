from fastapi import FastAPI,Response,HTTPException,status
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app=FastAPI(
    tags=['Posts']
)

class post(BaseModel):
    title: str
    content: str
    published: bool=True

while True:
    try:
        conn=psycopg2.connect(host='localhost', database='FastAPISM', user='postgres',password='chirag',cursor_factory=RealDictCursor)
        cursor=conn.cursor( )
        print("Database connected ")
        break
    except Exception as error:
        print("Cannt ")
        print("error:",error)
        time.sleep(2)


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
def get_post():
    cursor.execute("""SELECT * from posts""")
    all_posts= cursor.fetchall()
    return {"data":all_posts}


@app.get("/posts/{id}",status_code=status.HTTP_200_OK)
def get_post_by_id(id:int):
    cursor.execute("""SELECT * from posts where id=%s""",(id,))
    post=cursor.fetchone()

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id:{id} not found")
    
    return {"data":post}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(post:post):
    # post_dict=post.dict()
    cursor.execute("""INSERT into posts (title,content,published) VALUES (%s,%s,%s) RETURNING * """,(post.title,post.content,post.published))
    new_post=cursor.fetchone()
    conn.commit()   

    return {"message":new_post}

@app.put("/posts/{id}")
def update_post(id:int,post:post):

    cursor.execute("""update posts set title=%s, content=%s, published=%s where id=%s  RETURNING *""",(post.title,post.content,post.published,str(id),))
    updated_post=cursor.fetchone()
    conn.commit()
    if updated_post==None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post not find with id: {id}")


    return {"message":"post updated","data":updated_post}


@app.delete("/posts/{id}",status_code=status.HTTP_202_ACCEPTED)
def delete_post(id:int):
    cursor.execute("""DELETE from posts where id=%s RETURNING *""",(id,))
    del_post=cursor.fetchone()
    conn.commit()
    return {"message":f"post with id: {id} deleted!!","del_post":del_post}



