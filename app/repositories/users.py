from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import users, idcard_infos


async def insert_user(db: AsyncSession, firstname: str, lastname: str, username: str, password: str):
    new_user = users.Users(
        firstname=firstname,
        lastname=lastname,
        username=username,
        password=password
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return new_user

async def get_user_by_id(db: AsyncSession, user_id: int):
    result = await db.execute(select(users.Users).where(users.Users.id == user_id))
    return result.scalar_one_or_none()


async def get_user_by_username_password(db: AsyncSession, username: str, password: str):
    result = await db.execute(select(users.Users).where(users.Users.username == username, users.Users.password == password))
    return result.scalar_one_or_none()

