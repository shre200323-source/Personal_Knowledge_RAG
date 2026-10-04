from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database.database import get_db
from model.db_model import Department


from sqlalchemy.ext.asyncio import AsyncSession

async def create_department(name: str, pdf_name: str):

    async for db in get_db():

        department = Department(
            Department=name,
            Pdfs=pdf_name
        )

        db.add(department)

        await db.commit()
        await db.refresh(department)

        return department

