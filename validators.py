ALLOWED_DEPARTMENTS = {"IT", "Admin", "Finance", "HR", "Operations"}

def validate_record_input(name: str, department: str, value: float):
    if not name or not name.strip():
        raise ValueError("Record name cannot be empty")

    if department not in ALLOWED_DEPARTMENTS:
        raise ValueError(
            f"Invalid department. Allowed: {', '.join(ALLOWED_DEPARTMENTS)}"
        )

    if value <= 0:
        raise ValueError("Value must be greater than zero")
