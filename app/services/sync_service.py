from pymongo import MongoClient
from app.config import settings

# Establish connection with external MongoDB
external_client = MongoClient(
    settings.external_mongo_url,
    serverSelectionTimeoutMS=5000,
    retryWrites=True
)
# Select external database
external_db = external_client[settings.database_name]
external_metrics = external_db["metrics"]

def synchronize_event(event):
    """
    Synchronize metric events with external MongoDB.
    Returns:
        None: Performs synchronization in external MongoDB.
    Description:
        This function synchronizes metric changes
        with an external MongoDB database.
    """
    operation = event["operation"]
    metric_id = event["document_id"]
    # # Insert or replace metric in external MongoDB
    if operation in ("insert", "replace"):
        payload = event["payload"]
        external_metrics.replace_one(
            {"_id": metric_id},
            payload,
            upsert=True
        )

    elif operation == "delete":
        external_metrics.delete_one(
            {"_id": metric_id}
        )