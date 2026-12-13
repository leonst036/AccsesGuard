import getpass
import os
import sys
import bcrypt
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()


mongo_uri = os.getenv("MONGO_URI") or os.getenv("MONGODB_URI")
if not mongo_uri:
    print("Error: MONGO_URI or MONGODB_URI not found in environment variables.")
    sys.exit(1)

# Connect to MongoDB
try:
    client = MongoClient(mongo_uri)
    client.admin.command("ping")
except Exception as e:
    print(f"Error connecting to MongoDB: {e}")
    sys.exit(1)

# Get user details
email = input("Enter email: ").strip().lower()
password = getpass.getpass("Enter password: ")

password_bytes = password.encode("utf-8")
if not email or len(email) > 254 or not password_bytes or len(password_bytes) > 72:
    print("Error: Enter a valid email and a password of 1-72 UTF-8 bytes.")
    client.close()
    sys.exit(1)

# Hash the password
hashed_password = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")

# Create or update user
try:
    db = client["AcCsesGuard"]
    db.users.update_one(
        {"email": email},
        {
            "$set": {"email": email, "password_hash": hashed_password},
            "$unset": {"password": ""},
        },
        upsert=True,
    )
    print("User registered or updated successfully.")
except PyMongoError as e:
    print(f"Database error while inserting user: {e}")
finally:
    client.close()