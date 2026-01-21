from fastapi import APIRouter,Depends,HTTPException
from app.schemas import MakeUser,GetUser,UserUpdate
from sqlalchemy.orm import Session
from app.db import SessionLocal,get_db
from app.models import User
from app.utils import hash_password,verify_password
from app.oauth2 import oauth2_scheme
router = APIRouter(prefix = "/users",tags =["users"])

@router.post("/")
def create_user(payload : MakeUser,db : Session = Depends(get_db)):
    hashed_pwd = hash_password(payload.password)
    user = User(username=payload.username,email=payload.email,password=hashed_pwd)
    db.add(user)
    db.commit()
    db.refresh(user)
    return "User created succesfully"
@router.get("/",response_model=list[GetUser])
def get_user(db : Session = Depends(get_db)):
    users = db.query(User).all()
    if not users:
        raise HTTPException(status_code=404,detail="No Users are created")
    return users

@router.get("/{id}",response_model = GetUser)
def get_individual_user(id : int,db : Session = Depends(get_db)):
    user_data = db.query(User).filter(User.id == id).first()
    if not user_data:
        raise HTTPException(status_code=404,detail="Task details not found")
    return 

@router.put("/{id}")
def update_user_data(id : int,payload : UserUpdate,db:Session=Depends(get_db)):
    users = db.query(User).filter(User.id == id).first()
    if not users:
        raise HTTPException(status_code=404,detail="No user found with these details")
    users.username=payload.username
    users.email=payload.email
    db.commit()
    db.refresh(users)
    return {"Message" :"User updated successfully"}

@router.delete("/{id}")
def delete_user(id : int,db:Session = Depends(get_db)):
    users = db.query(User).filter(User.id == id).first()
    if not users: 
        raise HTTPException(status_code=404,detail="No user found with this id")
    db.delete(users)
    db.commit()
    return {"Message" : "User is deleted sucessfully"}