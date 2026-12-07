from pydantic import BaseModel, ConfigDict
from typing import Optional

class UserSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool] = None
    admin: Optional[bool] = None

    class Config:
        from_attributes = True

    class OrderShema(BaseModel):
        user_id: int

    class config:
        from_attributes= True

class LoginSchema(BaseModel):
    email: str
    password: str

    class Config:
        from_attributes = True
        