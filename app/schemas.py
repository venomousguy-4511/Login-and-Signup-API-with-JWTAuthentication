from pydantic import BaseModel,EmailStr
class MakeUser(BaseModel):
    username : str
    email : EmailStr
    password : str
class GetUser(BaseModel):
    id : int
    username : str
    email : EmailStr
    is_active : bool
class UserUpdate(BaseModel):
    id : int
    username: str
    email : EmailStr
class UserLogin(BaseModel):
    username : str
    password : str

