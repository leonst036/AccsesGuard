from services.uptime.uptimeMonitor import register_service_monitoring
from database.DatabaseManager import DatabaseManager

# Connect to db
db_manager = DatabaseManager()

try:
    db_manager.connect()
    print(register_service_monitoring(db_manager))
finally:
    db_manager.close()