from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

from src.core.settings import get_settings

Base = declarative_base()
settings = get_settings()

engine = create_async_engine(
    url=settings.DATABASE_URL,
    echo=settings.DATABASE_ECHO
)

AsyncSessionlocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
    autocommit=False
)

async def get_session():
    async with AsyncSessionlocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            print(e)
            session.rollback()
            raise
        finally:
            session.close()
