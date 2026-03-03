
@app.__--is a decorator
hello
--@app.get -->send a get request to api

//imp
from fastapi.params import Body
@app.post("/posts")
async def createPost(payload:dict=Body(...)):
    print(payload)
    return{"posts": f"title {payload['name']} content {payload['content']} "}


from pydantic import BaseModel
--Pydantic -- use to define the schema so the data which is sended by the user has proper schema and it is validated