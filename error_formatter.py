def format_error(message: str) -> str:
    return f"""
❌ Operation Failed

Reason:
{message}

Please contact support if the issue persists.
""".strip()
