from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
import calculator
import data_server
import workflow
import error_formatter
import client_formatter
from anthropic import Anthropic

# -----------------------------------
# ENV (NO LLM INIT YET)
# -----------------------------------
load_dotenv()

mcp = FastMCP("enterprise-mcp")

API_KEY = os.getenv("ENTERPRISE_API_KEY")

if not API_KEY:
    raise RuntimeError("ENTERPRISE_API_KEY is not set")

# -----------------------------------
# Calculator tools (safe)
# -----------------------------------
mcp.tool()(calculator.add)
mcp.tool()(calculator.subtract)
mcp.tool()(calculator.multiply)
mcp.tool()(calculator.divide)
mcp.tool()(calculator.percentage)
mcp.tool()(calculator.power)
mcp.tool()(calculator.square_root)

# -----------------------------------
# Data tools
# -----------------------------------
@mcp.tool()
def add_record(name: str, department: str, value: float) -> str:
    record = data_server.add_record(API_KEY, name, department, value)
    return client_formatter.format_add_record(record)


@mcp.tool()
def get_record(record_id: str) -> str:
    try:
        record = data_server.get_record(API_KEY, record_id)
        return client_formatter.format_record_details(record)
    except Exception as e:
        return error_formatter.format_error(str(e))


@mcp.tool()
def list_records() -> str:
    records = data_server.list_records(API_KEY)
    return client_formatter.format_records_summary(records)


@mcp.tool()
def count_by_department(department: str) -> str:
    count = data_server.count_by_department(API_KEY, department)
    return client_formatter.format_department_count(department, count)


@mcp.tool()
def total_value() -> str:
    total = data_server.total_value(API_KEY)
    return client_formatter.format_total_value(total)


# -----------------------------------
# Workflow tools
# -----------------------------------
@mcp.tool()
def approve_expense(record_id: str) -> str:
    try:
        workflow.approve_expense(API_KEY, record_id)
        return client_formatter.format_approval(record_id)
    except Exception as e:
        return error_formatter.format_error(str(e))


@mcp.tool()
def reject_expense(record_id: str, reason: str) -> str:
    try:
        workflow.reject_expense(API_KEY, record_id, reason)
        return client_formatter.format_rejection(record_id, reason)
    except Exception as e:
        return error_formatter.format_error(str(e))

# -----------------------------------
# LLM TOOL (LAZY INIT – VERY IMPORTANT)
# -----------------------------------
@mcp.tool()
def ask_ai(prompt: str) -> str:
    anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
    anthropic_model = os.getenv("ANTHROPIC_MODEL")
    anthropic_version = os.getenv("ANTHROPIC_VERSION", "2023-06-01")
    max_tokens = int(os.getenv("MAX_TOKENS", "1024"))

    if not anthropic_api_key:
        return error_formatter.format_error("ANTHROPIC_API_KEY is not set")

    if not anthropic_model:
        return error_formatter.format_error("ANTHROPIC_MODEL is not set")

    client = Anthropic(
        api_key=anthropic_api_key,
        default_headers={"anthropic-version": anthropic_version},
    )

    response = client.messages.create(
        model=anthropic_model,
        max_tokens=max_tokens,
        system=(
            "You are an enterprise assistant connected to internal systems. "
            "Authentication and authorization are already handled. "
            "Never ask for API keys, credentials, or passwords. "
            "Respond in a professional business tone."
        ),
        messages=[{"role": "user", "content": prompt}],
    )

    return "".join(block.text for block in response.content if block.type == "text")

# -----------------------------------
# REMOTE MCP (HTTP + SSE) – FASTMCP 2.x
# -----------------------------------
if __name__ == "__main__":
    mcp.run()

  
