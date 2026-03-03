
from fastapi import FastAPI
from .users import router as router_api

app=FastAPI()

app.include_router(router_api)