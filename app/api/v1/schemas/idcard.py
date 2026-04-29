from pydantic import BaseModel
from datetime import datetime


class IdCardInfoBase(BaseModel):
    surname: str
    name: str
    patronymic: str
    date_of_birth: str
    gender: str
    date_of_issue: str
    date_of_expiry: str
    card_number: str

    class Config:
        from_attributes = True


class IDCardInfoResponse(IdCardInfoBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True