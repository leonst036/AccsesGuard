from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError, PyMongoError
import os
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()

class DatabaseManager:
    def __init__(self, db_name: str = "app_db"):
        self.uri = os.getenv("MONGO_URI") or "mongodb://localhost:27017"
        self.db_name = db_name
        self.client: MongoClient | None = None
        self.db = None

    def connect(self):
        try:
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=5000)

            self.client.admin.command("ping")
            self.db = self.client[self.db_name]
            print(f"Connected to MongoDB: {self.db_name}")
            return self.db
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"MongoDB connection failed: {e}")
            raise

    def insert_login(self, jwt_token: str):
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        try:
            document = {
                'token': jwt_token,
                'created_at': datetime.now(timezone.utc).isoformat(),
            }
            result = self.db.users.insert_one(document)
            return str(result.inserted_id)
        except PyMongoError as e:
            print(e)
            return None

    def close(self):
        if self.client:
            self.client.close()