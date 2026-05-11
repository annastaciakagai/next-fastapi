from pydantic import BaseModel

# User schema for creating a new user
class UserCreate(BaseModel): 
    fullname: str
    email: str
    password: str
    

# User schema for reading user data
class UserRead(BaseModel):
    id: int
    fullname: str
    email: str

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: str
    password: str
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"