from pymongo import MongoClient
from app.config import settings

# Create a connection between the Python application and MongoDB.
client = MongoClient(
    settings.primary_mongo_url,
    serverSelectionTimeoutMS=5000,
    retryWrites=True
)
# MongoDB creates the database when data is first written.
database = client[settings.database_name]
metrics_collection = database["metrics"]
outbox_collection = database["sync_outbox"]


def check_database_connection():
    """
    Check whether the application can communicate with MongoDB.
    How it works:
        1. Sends a ping command to the MongoDB server.
        2. MongoDB responds if the connection is available.
        3. Returns True when the connection is successful.
    Returns:
        bool: True if MongoDB is reachable.
    """
    # Send a ping command to verify database connectivity.
    client.admin.command("ping")
    return True