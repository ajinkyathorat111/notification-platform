from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from typing import AsyncGenerator
from utils.constants import SQLALCHEMY_DATABASE_URL
import asyncio


engine = create_async_engine(SQLALCHEMY_DATABASE_URL,
    pool_size=20, 
    max_overflow=50,      
    pool_pre_ping=True,  
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def init_models():
    # 3. Use engine.begin() to acquire a connection and run schema creation synchronously 
    async with engine.begin() as conn:
        # run_sync passes the underlying connection object to create_all
        await conn.run_sync(Base.metadata.create_all, checkfirst=True)
        print("Tables checked and created if they did not exist.")


asyncio.run(init_models())


async def get_db() -> AsyncGenerator:
    async with AsyncSessionLocal() as session:
        yield session

