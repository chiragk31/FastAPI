
from fastapi import FastAPI
from .routers.users import router as router_user
from .routers.posts2 import router as router_post
from .routers.auth import router as router_auth
from .database import engine
from . import models
#to create the table automatically  
models.Base.metadata.create_all(bind=engine)

app=FastAPI()



app.include_router(router_user)
app.include_router(router_post)
app.include_router(router_auth)

