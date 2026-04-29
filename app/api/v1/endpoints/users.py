from datetime import datetime
from fastapi import APIRouter, Form, HTTPException
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.responses import JSONResponse
from app.core.database import get_db
from app.core.security import create_access_token, REFRESH_TOKEN_EXPIRE_TIME, get_current_user
from app.repositories.users import get_user_by_username_password, insert_user
from app.api.v1.schemas.user import UserBase

router = APIRouter(tags=["users"])


@router.post("/register")
async def register_user(
    db: AsyncSession = Depends(get_db), 
    firstname: str = Form(...),
    lastname: str = Form(...),
    username: str = Form(...),
    password: str = Form(...)
):
    user_info = await get_user_by_username_password(db, username, password)

    if user_info:
        raise HTTPException(status_code=400, detail="User with the same username already exists")
    
    new_user = await insert_user(db, firstname=firstname, lastname=lastname, username=username, password=password)
    
    if not new_user:
        raise HTTPException(status_code=400, detail="Failed to register new user")

    return JSONResponse(content={"message": "User registered successfully"}, status_code=201)


@router.post("/login")
async def user_login(db: AsyncSession = Depends(get_db), username: str = Form(...), password: str = Form(...)):
    user_info = await get_user_by_username_password(db, username, password)

    if not user_info:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    user = {
        "user_id": user_info.id,
        "firstname": user_info.firstname,
        "lastname": user_info.lastname,
        "username": user_info.username,
    }

    access_token = create_access_token(
        user
    )

    refresh_token = create_access_token(
        user,
        expire_time=REFRESH_TOKEN_EXPIRE_TIME,
        refresh=True
    )
    return JSONResponse(
        content={
            "message": "Login Successful"
        },
        headers={
            "Authorization": f"Bearer {access_token}",
            "X-Refresh-Token": refresh_token
        }
    )