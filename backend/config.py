"""
Database configuration and connection
"""
import os
from motor.motor_asyncio import AsyncClient, AsyncDatabase
from dotenv import load_dotenv

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "qc_generator")

client: AsyncClient = None
db: AsyncDatabase = None

async def connect_to_mongo():
    """Connect to MongoDB"""
    global client, db
    client = AsyncClient(MONGODB_URL)
    db = client[DB_NAME]
    print("✓ Connected to MongoDB")

async def disconnect_from_mongo():
    """Disconnect from MongoDB"""
    global client
    if client:
        client.close()
        print("✓ Disconnected from MongoDB")

def get_database() -> AsyncDatabase:
    """Get database instance"""
    return db
