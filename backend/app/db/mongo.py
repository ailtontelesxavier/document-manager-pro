from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import get_settings

settings = get_settings()
client = AsyncIOMotorClient(settings.MONGODB_URL)
database = client[settings.MONGODB_DB]

def get_mongo_db():
    return database
