from datetime import datetime, timezone
from uuid import uuid4

from app.database import (client,metrics_collection,outbox_collection)


def save_metric(data):
    """
    Insert infrastructure monitoring data into Primary MongoDB.
    The transaction ensures that the metric and its
    synchronization event are committed together.
    """
    metric_id = str(uuid4())
    event_id = str(uuid4())
    now = datetime.now(timezone.utc)
    document = {
        "_id": metric_id,
        **data,
        "created_at": now,
        "updated_at": now
    }
    event = {
        "_id": event_id,
        "operation": "insert",
        "document_id": metric_id,
        "payload": document,
        "status": "pending",
        "attempts": 0,
        "created_at": now
    }
    with client.start_session() as session:
        with session.start_transaction():
            metrics_collection.insert_one(
                document,
                session=session
            )
            outbox_collection.insert_one(
                event,
                session=session
            )
    return document


def get_all_metrics():
    """
    Retrieve all infrastructure monitoring records.
    Returns:
        A list of metric documents from Primary MongoDB.
    """
    return list(metrics_collection.find())


def get_metric(metric_id):
    """
    Retrieve a particular metric using its unique ID.
    Args:
        metric_id: Unique metric identifier.
    Returns:
        Matching document or None if not found.
    """
    return metrics_collection.find_one(
        {"_id": metric_id}
    )


def update_metric(metric_id, data):
    """
    Update an existing monitoring record.
    Returns:
        Updated document or None if the metric does not exist.
    """
    event_id = str(uuid4())
    with client.start_session() as session:
        with session.start_transaction():
            result = metrics_collection.update_one(
                {"_id": metric_id},
                {
                    "$set": {
                        **data,
                        "updated_at": datetime.now(timezone.utc)
                    }
                },
                session=session
            )
            if result.matched_count == 0:
                return None
            updated = metrics_collection.find_one(
                {"_id": metric_id},
                session=session
            )
            outbox_collection.insert_one(
                {
                    "_id": event_id,
                    "operation": "replace",
                    "document_id": metric_id,
                    "payload": updated,
                    "status": "pending",
                    "attempts": 0,
                    "created_at": datetime.now(timezone.utc)
                },
                session=session
            )
    return updated


def delete_metric(metric_id):
    """
    Delete a monitoring record from Primary MongoDB.
    Steps:
        1. Start a MongoDB transaction.
        2. Delete the requested metric.
        3. Check whether the record existed.
        4. Create an outbox delete event.
        5. Commit the transaction.
    Returns:
        True if deletion succeeds.
        False if the metric does not exist.
    """
    event_id = str(uuid4())
    with client.start_session() as session:
        with session.start_transaction():
            result = metrics_collection.delete_one(
                {"_id": metric_id},
                session=session
            )
            if result.deleted_count == 0:
                return False
            outbox_collection.insert_one(
                {
                    "_id": event_id,
                    "operation": "delete",
                    "document_id": metric_id,
                    "status": "pending",
                    "attempts": 0,
                    "created_at": datetime.now(timezone.utc)
                },
                session=session
            )
    return True