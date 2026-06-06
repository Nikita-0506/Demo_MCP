import uuid
from db import records_collection
from auth import authenticate, authorize
from datetime import datetime
from validators import validate_record_input

def add_record(
    api_key: str,
    name: str,
    department: str,
    value: float
):
    """
    Business-friendly record creation.
    record_id and audit fields are handled internally.
    """

    validate_record_input(name, department, value)


    # ---- Authentication & Authorization ----
    user = authenticate(api_key)
    authorize(user, ["admin", "user"])

    # ---- System-generated fields ----
    record_id = str(uuid.uuid4())[:8]   # short, business-friendly ID
    created_at = datetime.utcnow()

    record = {
        # ---- Business fields ----
        "record_id": record_id,
        "name": name,
        "department": department,
        "value": value,

        # ---- Internal system fields ----
        "status": "PENDING",
        "created_by": user["username"],
        "created_at": created_at
    }

    records_collection.insert_one(record)

    # ---- Return ONLY business-relevant data ----
    return {
        "record_id": record_id,
        "name": name,
        "department": department,
        "value": value,
        "status": "PENDING"
    }

def get_record(api_key: str, record_id: str):
    authenticate(api_key)

    record = records_collection.find_one(
        {"record_id": record_id},
         {
            "_id": 0,
            "record_id": 1,
            "name": 1,
            "department": 1,
            "value": 1,
            "status": 1   
        }
    )

    if not record:
        raise ValueError("Record not found")

    return record


def list_records(api_key: str):
    authenticate(api_key)

    return list(
        records_collection.find(
            {},
            {
                "_id": 0,
                "record_id": 1,
                "name": 1,
                "department": 1,
                "value": 1,
                "status": 1
            }
        )
    )


def count_by_department(api_key: str, department: str) -> int:
    authenticate(api_key)
    return records_collection.count_documents({"department": department})


def total_value(api_key: str) -> float:
    authenticate(api_key)
    pipeline = [{"$group": {"_id": None, "total": {"$sum": "$value"}}}]
    result = list(records_collection.aggregate(pipeline))
    return result[0]["total"] if result else 0.0
