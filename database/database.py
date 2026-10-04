from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import text


MYSQL_USER = "root"
MYSQL_PASSWORD = "sql2024pwd"
MYSQL_HOST = "localhost"
MYSQL_PORT = 3306
DB_NAME = "Rag_Database"


# Connection to MySQL SERVER, without selecting a database
SERVER_URL = (
    f"mysql+asyncmy://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}"
)

server_engine = create_async_engine(
    SERVER_URL,
    echo=True
)


# Connection to the actual application database
DATABASE_URL = (
    f"mysql+asyncmy://{MYSQL_USER}:{MYSQL_PASSWORD}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{DB_NAME}"
)

engine = create_async_engine(
    DATABASE_URL,
    echo=True
)


SessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


async def create_database():
    async with server_engine.begin() as conn:
        await conn.execute(
            text(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}`")
        )


async def get_db():
    async with SessionLocal() as session:
        yield session