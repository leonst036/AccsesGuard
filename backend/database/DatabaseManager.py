from bson import ObjectId
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from datetime import datetime, timezone
import os
from dotenv import load_dotenv

load_dotenv()

# TODO: Add more error catching


class DatabaseManager:
    def __init__(self, db_name: str = "AcCsesGuard"):
        self.uri = (
            os.getenv("MONGO_URI")
            or os.getenv("MONGODB_URI")
            or "mongodb://localhost:27017"
        )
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

    def find_user_by_email(self, email: str):
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        return self.db.users.find_one({"email": email})

    def get_monitored_services_from_user(self, email: str):
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        return self.db.services.find_one({"email": email})

    def get_service_information(self, service_id):
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        service = self.db.services.find_one({"ServiceID": service_id})
        service_ip = service["ServiceIp"]
        service_name = service["ServiceName"]
        return service_ip, service_name

    def get_all_services(self):
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        try:
            return self.db.services.find()
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"MongoDB connection failed: {e}")
            return False

    def insert_ping_results(self, results: dict[str, bool]) -> None:
        if self.db is None:
            raise ConnectionFailure("MongoDB connection failed")
        if not results:
            return

        checked_at = datetime.now(timezone.utc)
        documents = [
            {"ServiceID": service_id, "PingResult": success, "CheckedAt": checked_at}
            for service_id, success in results.items()
        ]
        self.db.ping_results.insert_many(documents)

    def close(self):
        if self.client:
            self.client.close()