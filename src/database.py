from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from src import config

DB_USERNAME = config.DB_USERNAME
DB_NAME = config.DB_NAME
DB_HOST = config.DB_HOST
DB_PASSWORD = config.DB_PASSWORD

SQLALCHEMY_DATABASE_URL = f"mysql+aiomysql://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL
)
AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False, autocommit = False, autoflush=False
)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session