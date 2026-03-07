
from fastapi import APIRouter,Depends,HTTPException,status
from .. import database,schemas,models,utils,oauth2
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session


router=APIRouter(tags=['Auth'])

@router.post('/login',response_model=schemas.Token)

def login(creds:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):

    user=db.query(models.Users).filter(models.Users.email==creds.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Invalid Credentials")
    
    if not utils.verify_user(creds.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Invalid Credentials")
    
    access_token=oauth2.create_access_tooken(data={"user_id":str(user.id)})


    return {"access_token":access_token,"token_type":"bearer"}



