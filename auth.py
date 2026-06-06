from db import users_collection

ROLES = {"admin", "manager", "user"}

def authenticate(api_key: str) -> dict:
    user = users_collection.find_one({"api_key": api_key})
    if not user:
        raise PermissionError("Invalid API key")
    return user

def authorize(user: dict, allowed_roles: list):
    if user["role"] not in allowed_roles:
        raise PermissionError("Access denied")
