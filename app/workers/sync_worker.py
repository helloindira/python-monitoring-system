import time
from datetime import datetime, timezone, timedelta
from pymongo import ReturnDocument
from app.database import outbox_collection
from app.services.sync_service import synchronize_event


def process_event():
    """
    Process one pending synchronization event.
    Workflow:
        1. Fetch the oldest pending event.
        2. Check whether its retry time has arrived.
        3. Mark the event as processing.
        4. Synchronize the event with external MongoDB.
        5. Mark the event as synced after success.
        6. Retry failed events using exponential backoff.
    Returns:
            True  - An event was picked for processing.
            False - No eligible pending event was found
    """
    now = datetime.now(timezone.utc)
    event = outbox_collection.find_one_and_update(
        {
            "status": "pending",
            "next_attempt_at": {"$lte": now}
        },
        {
            "$set": {
                "status": "processing",
                "locked_at": now
            }
        },
        sort=[("created_at", 1)],
        return_document=ReturnDocument.AFTER
    )
    if not event:
        return False
    try:
        synchronize_event(event)
        outbox_collection.update_one(
            {"_id": event["_id"]},
            {
                "$set": {
                    "status": "synced",
                    "synced_at": datetime.now(timezone.utc)
                }
            }
        )
    except Exception as error:
        attempts = event.get("attempts", 0) + 1
        delay = min(2 ** attempts, 300)
         # Schedule the event for another attempt
        outbox_collection.update_one(
            {"_id": event["_id"]},
            {
                "$set": {
                    "status": "pending",
                    "attempts": attempts,
                    "last_error": str(error),
                    "next_attempt_at": (
                        datetime.now(timezone.utc)
                        + timedelta(seconds=delay)
                    )
                }
            }
        )
    return True

def start_worker():
    """
    Start the background event-processing worker.
    Continuously checks the outbox collection
    for pending synchronization events.
    If no event is available, waits for 2 seconds.
    If an unexpected worker error occurs, waits
    for 5 seconds before continuing.
    """
    while True:
        try:
            processed = process_event()
            if not processed:
                time.sleep(2)
        except Exception as error:
            print("Worker error:", error)
            time.sleep(5)

# Execute worker when this file runs directly
if __name__ == "__main__":
    start_worker()