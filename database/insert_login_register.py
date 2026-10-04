from fastapi import Depends
from database.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from model.db_model import Users
from schemas.login_schema import Login,Register

