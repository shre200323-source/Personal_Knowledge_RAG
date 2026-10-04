from pydantic import BaseModel

class Login(BaseModel):
    username:str
    password:str
   



class Register(BaseModel):
    name:str
    username:str
    password:str
    role:str
    
