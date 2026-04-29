from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.core.database import Base


class IdCardInfos(Base):
    __tablename__ = "idcard_infos"

    id = Column(Integer, primary_key=True, index=True)
    surname = Column(String, index=True, nullable=False)
    name = Column(String, index=True, nullable=False)
    patronymic = Column(String, index=True, nullable=False)
    date_of_birth = Column(String, index=True, nullable=False)
    gender = Column(String, index=True, nullable=False)
    date_of_issue = Column(String, index=True, nullable=False)
    date_of_expiry = Column(String, index=True, nullable=False)
    card_number = Column(String, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
