from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker
from app.core.config import settings 

#the engine manages our database connectons
engine=create_async_engine(settings.database_url)

sessionLocal=async_sessionmaker(engine,expire_on_commit=False)

async def get_db():
    async with sessionLocal() as session:
        yield session
