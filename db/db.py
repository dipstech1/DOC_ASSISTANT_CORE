# db.py
import motor.motor_asyncio
from core.config import (MONGO_URI, DB_NAME)

MONGO_URI = MONGO_URI
DATABASE_NAME = DB_NAME if DB_NAME else "doc_assistant"

# client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)

# def get_database() -> motor.motor_asyncio.AsyncIOMotorDatabase:
#     return client[DATABASE_NAME]

client = None
database = None

async def connect_db():
    """
    Establishes the MongoDB connection.
    This function should be called at application startup (e.g., in FastAPI's startup event).
    """
    global client, database
    try:
        client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
        database = client[DATABASE_NAME] 
        print("MongoDB connected successfully!")
    except Exception as e:
        print(f"Error connecting to MongoDB: {e}")

def close_db():
    """
    Closes the MongoDB connection.
    This function should be called at application shutdown (e.g., in FastAPI's shutdown event).
    """
    global client
    if client:
        client.close()
        print("MongoDB connection closed.")

def get_collection(collection_name: str):
    """
    Retrieves a specific collection by name using the get_collection method.
    """
    if database is None:
        raise Exception("Database connection not established.")
    # The get_collection method is a standard way to access a collection
    return database.get_collection(collection_name)