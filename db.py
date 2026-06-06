from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "enterprise_mcp")

try:
    client = MongoClient(
        MONGO_URI,
        serverSelectionTimeoutMS=3000  # 3 seconds max
    )
    client.server_info()  # force connection check
except Exception as e:
    raise RuntimeError(f"MongoDB connection failed: {e}")

db = client[DB_NAME]

records_collection = db["records"]
users_collection = db["users"]
