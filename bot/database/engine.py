import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite+aiosqlite:///vigilpulse.db"

engine: AsyncEngine = create_async_engine(
    DATABASE_URL,
    echo=False,
)