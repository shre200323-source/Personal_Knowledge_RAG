from model.db_model import User,Department
from database.database import get_db
from fastapi import APIRouter,HTTPException,Depends
from schemas.login_schema import Login
from sqlalchemy import select
from jose import jwt
from config import ALGORITHM,SECRET_KEY
from sqlalchemy.ext.asyncio import AsyncSession
from config import expire

router=APIRouter()
@router.post("/login")
async def login(request:Login,db:AsyncSession = Depends(get_db)):
    user = await db.execute(
        select(User).where(
            User.name == request.username
        )
    )
    user = user.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="User does not exist"
        )
    else:
        if user.password==request.password:
            department = await db.execute(
                select(Department).where(
                    Department.id == user.department_id
                )
            )

            department = department.scalar_one_or_none()
            department_name=department.Department

            payload = {
                "sub":str(user.id),
                "department": department_name
            }

            token=jwt.encode(
                payload,
                SECRET_KEY,
                algorithm = ALGORITHM
            )

            return {
                "message" : "Login Successful",
                "access_token":token,
                "token_type":"bearer",
                "expire":expire
            }


        else:
            raise HTTPException(
                status_code=401,
                detail="Invalid Credentials"
            )