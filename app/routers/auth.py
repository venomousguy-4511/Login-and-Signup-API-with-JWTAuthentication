from fastapi import APIRouter,Depends,HTTPException
from app.schemas import MakeUser,GetUser,UserUpdate,UserLogin
from app.models import User
from sqlalchemy.orm import Session
from app.db import SessionLocal,get_db
from app.utils import hash_password,verify_password
from app.oauth2 import create_access_token,oauth2_scheme
router = APIRouter(prefix="/Login",tags=["auth"])
@router.post("/")
def login_validation(Details : UserLogin,db :Session = Depends(get_db)):
    user = db.query(User).filter(User.username == Details.username).first()
    if not user or not verify_password(Details.password,user.password):
        raise HTTPException(status_code=403,detail = "Invalid Credentials")
    token = create_access_token(data={"user_id": user.id})
    return {"access_token": token, "token_type": "bearer"}
