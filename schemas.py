from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool] #Bool ou None
    admin: Optional[bool] #Bool ou None

    #Para conseguir conectar este Schema à base de dados
    class Config:
        from_attribute = True

class OrderSchema(BaseModel):
    user_id: int

    class Config:
    from_attribute = True
# Schema vão devolver sempre Jason