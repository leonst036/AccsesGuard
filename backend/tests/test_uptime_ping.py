from services.uptime.uptimeMonitor import ping_service
from database.DatabaseManager import DatabaseManager

service_id = "2" # Change this id to any id existing in your database

# Connect to db
db_manager = DatabaseManager()

try:
    db_manager.connect()
    print(ping_service(service_id, db_manager))
finally:
    db_manager.close()