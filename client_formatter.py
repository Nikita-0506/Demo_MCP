from typing import List, Dict


# ---------- 1. Add Record – Professional Response ----------

def format_add_record(record: Dict) -> str:
    return f"""
✅ Record Created Successfully

Record ID: {record.get('record_id', 'N/A')}
Name: {record.get('name', 'N/A')}
Department: {record.get('department', 'N/A')}
Value: ₹{record.get('value', 0):,}
Status: {record.get('status', 'N/A')}

This record is now awaiting approval.
""".strip()


# ---------- 2. Get Record – Details View ----------

def format_record_details(record: Dict) -> str:
    return f"""
📄 Record Details

Record ID: {record.get('record_id', 'N/A')}
Name: {record.get('name', 'N/A')}
Department: {record.get('department', 'N/A')}
Value: ₹{record.get('value', 0):,}
Status: {record.get('status', 'N/A')}
""".strip()


# ---------- 3. Count by Department ----------

def format_department_count(department: str, count: int) -> str:
    return f"""
📊 Department Summary

The {department} department currently has {count} records.
""".strip()


# ---------- 4. Total Value of Records ----------

def format_total_value(total: float) -> str:
    return f"""
💰 Total Records Value

The total value of all records is ₹{total:,.0f}.
""".strip()


# ---------- 5. Records Summary Table ----------

def format_records_summary(records: List[Dict]) -> str:
    output = "📋 Records Summary\n\n"
    output += "Record ID | Name | Department | Value | Status\n"
    output += "-" * 65 + "\n"

    for r in records:
        output += (
            f"{r.get('record_id', 'N/A')} | "
            f"{r.get('name', 'N/A')} | "
            f"{r.get('department', 'N/A')} | "
            f"₹{r.get('value', 0):,} | "
            f"{r.get('status', 'N/A')}\n"
        )

    return output.strip()


def format_approval(record_id: str) -> str:
    return f"""
✅ Record Approved Successfully

Record ID: {record_id}
Status: APPROVED
""".strip()


def format_rejection(record_id: str, reason: str) -> str:
    return f"""
❌ Record Rejected

Record ID: {record_id}
Reason: {reason}
Status: REJECTED
""".strip()
