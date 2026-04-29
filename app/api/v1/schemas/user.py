from pydantic import BaseModel

class UserBase(BaseModel):
    firstname: str
    lastname: str
    username: str
    password: str

    class Config:
        from_attributes = True