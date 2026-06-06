
from datetime import datetime
from db import records_collection
from auth import authenticate, authorize

def approve_expense(api_key: str, record_id: str) -> dict:
    user = authenticate(api_key)
    authorize(user, ["admin", "manager"])

    result = records_collection.update_one(
    {"record_id": record_id},
    {"$set": {
        "status": "APPROVED",
        "approved_by": user["username"],
        "approved_at": datetime.utcnow()
    }}
)

    if result.matched_count == 0:
        raise ValueError("Record not found")

    return {"record_id": record_id, "status": "APPROVED"}

def reject_expense(api_key: str, record_id: str, reason: str) -> dict:
    user = authenticate(api_key)
    authorize(user, ["admin", "manager"])

    result = records_collection.update_one(
    {"record_id": record_id},
    {
        "$set": {
            "status": "REJECTED",
            "rejected_by": user["username"],
            "rejected_at": datetime.utcnow(),
            "rejection_reason": reason
        }
    }
)

    if result.matched_count == 0:
        raise ValueError("Record not found")

    return {
        "record_id": record_id,
        "status": "REJECTED",
        "reason": reason
    }

