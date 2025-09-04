from src.config import Settings
from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker,AsyncSession

engine = create_async_engine(Settings.DATABASE_URL,echo=True)

SessionLocal = async_sessionmaker(engine,expire_on_complete=False,classs=AsyncSession)

async def get_session() -> AsyncSession:
    async with SessionLocal as session:
        try:
            yield session
        except Exception as e:
            session.rollback()
            raise
        finally:
            session.close()