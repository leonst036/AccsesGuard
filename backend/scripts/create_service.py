import ipaddress
import os
import sys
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

# Get service details
service_id = input("Enter service ID: ").strip()
owner_email = input("Enter owner email: ").strip().lower()
service_ip = input("Enter service IP: ").strip()
service_name = input("Enter service Name: ").strip().lower()

try:
    ipaddress.ip_address(service_ip)
except ValueError:
    print("Error: Enter a valid service IP address.")
    client.close()
    sys.exit(1)

if not service_id or not owner_email or len(owner_email) > 254:
    print("Error: Enter a service ID and a valid owner email.")
    client.close()
    sys.exit(1)

# Create service
try:
    db = client["AcCsesGuard"]
    db.services.insert_one(
        {
            "ServiceID": service_id,
            "OwnerEmail": owner_email,
            "ServiceIp": service_ip,
            "ServiceName": service_name,
        }
    )
    print("Service registered successfully.")
except PyMongoError as e:
    print(f"Database error while inserting service: {e}")
finally:
    client.close()
