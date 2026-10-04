from fastapi import FastAPI
from contextlib import asynccontextmanager
from controllers.chat_controller import router as chat_router
from controllers.health_controller import router as health_router
from controllers.upload_controller import router as upload_router
from controllers.ask_question import router as Ragservice_router
from controllers.delete_controller import router as Deleteservice_router
from controllers.mongodb_converstion_controller import router as mongodb_router
from controllers.get_all_doc_controller import router as GetAllDoc_router
from controllers.redis_controller import router as Redis_router
from controllers.login import router as Login_Router
from model.db_model import User,Department
from services.cache_redis_embeddings import create_cache_index

from database.database import (
    create_database,
    engine,
    Base
)



app = FastAPI(title="Personal knowledge Assistant")

@asynccontextmanager
async def lifespan(app: FastAPI):

    # 1. Create database if it doesn't exist
    await create_database()
    print("Tables registered:")
    print(Base.metadata.tables.keys())

    # 2. Create tables if they don't exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database and tables are ready.")
    create_cache_index()
    yield

    # Shutdown
    await engine.dispose()




app = FastAPI(lifespan=lifespan)

app.include_router(Login_Router)
app.include_router(chat_router)
app.include_router(health_router)
app.include_router(upload_router)
app.include_router(Ragservice_router)
app.include_router(Deleteservice_router)
app.include_router(mongodb_router)
app.include_router(GetAllDoc_router)
app.include_router(Redis_router)

