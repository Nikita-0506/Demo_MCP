🏢 Enterprise MCP Server – Secure Business Operations Platform

FastMCP · MongoDB · Role-Based Access Control · Workflow Engine · Anthropic Claude (Lazy Initialization)

A production-ready Enterprise Model Context Protocol (MCP) Server that exposes secure, auditable business tools (records management, approval workflows, analytics, calculators) to AI agents and clients — without leaking credentials or violating access controls.

This project demonstrates how enterprises should safely connect LLMs to internal systems using MCP, while enforcing authentication, authorization, validation, auditing, and professional user-facing responses.

1️⃣ What This System Does

This Enterprise MCP Server allows an AI agent or client to:

Create and manage business records (securely)

Run approval / rejection workflows (role-restricted)

Query department-wise and organization-wide metrics

Execute safe calculator utilities

Ask AI questions only after authorization

Receive clean, professional, human-readable responses

All while enforcing:

🔐 API-key authentication

🛡️ Role-Based Access Control (RBAC)

✅ Input validation

🧾 Audit trails (who did what, when)

❌ Standardized error responses

🧠 Lazy LLM initialization (cost & security safe)

2️⃣ High-Level Architecture
Client / AI Agent
        ↓
FastMCP Server (enterprise-mcp)
        ↓
------------------------------------------------
| Authentication & RBAC (auth.py)               |
| Input Validation (validators.py)              |
| Business Logic (data_server.py)               |
| Workflow Engine (workflow.py)                 |
| MongoDB (records, users collections)          |
| Response Formatting (client_formatter.py)     |
| Error Standardization (error_formatter.py)    |
| Optional Anthropic Claude Tool (ask_ai)        |
------------------------------------------------


This layered design ensures separation of concerns, security, and maintainability.

3️⃣ Core Modules Explained
🔐 Authentication & Authorization

File: auth.py

API-key based authentication

Role-based authorization

Centralized enforcement

authenticate(api_key)
authorize(user, allowed_roles)


Supported roles:

admin

manager

user

🗄️ Database Layer

File: db.py

MongoDB connection with timeout safety

Fail-fast startup validation

Collections:

users

records

This ensures the system never runs with an invalid database connection.

🧾 Business Data Services

File: data_server.py

Handles core business operations:

Create record (with validation)

Fetch single record

List all records

Count records by department

Calculate total value of records

All operations are:

✅ Validated

🔐 Authenticated

🛡️ Authorization-checked

🧾 Audit-aware

🔄 Workflow Engine

File: workflow.py

Implements controlled state transitions:

approve_expense() → Admin / Manager only

reject_expense() → Admin / Manager only

Each workflow action:

Updates record status

Stores actor identity

Stores timestamp

Keeps full audit trail

🧮 Calculator Utilities

File: calculator.py

Safe, deterministic math tools exposed as MCP tools:

add

subtract

multiply

divide (zero-safe)

percentage

power

square_root (non-negative only)

Designed as trusted tools for AI agents.

🎨 Response Formatting Layer

Files:

client_formatter.py

error_formatter.py

Responsibilities:

Business-friendly responses

Currency formatting

Status clarity

No raw DB objects

No stack traces exposed

This layer makes the system demo-ready and human-readable.

🧠 GenAI Tool (Optional, Safe)

Defined in: main.py

Key design principles:

Lazy initialization (LLM loads only when needed)

No credential exposure

Business-safe system prompt

Authorization already enforced before AI call

@mcp.tool()
def ask_ai(prompt: str) -> str:

4️⃣ Available MCP Tools
📌 Calculator Tools
Tool	Description
add	Addition
subtract	Subtraction
multiply	Multiplication
divide	Division with zero check
percentage	Percentage calculation
power	Exponent
square_root	Safe square root
📌 Record Management Tools
Tool	Role	Description
add_record	admin, user	Create new business record
get_record	all	Fetch record details
list_records	all	List all records
count_by_department	all	Department summary
total_value	all	Aggregate total
📌 Workflow Tools
Tool	Role	Description
approve_expense	admin, manager	Approve record
reject_expense	admin, manager	Reject record with reason
📌 AI Tool
Tool	Description
ask_ai	Ask enterprise-safe AI questions
5️⃣ Environment Configuration

Create a .env file:

# MongoDB
MONGO_URI=mongodb://localhost:27017
DB_NAME=enterprise_mcp

# MCP
ENTERPRISE_API_KEY=your_internal_api_key

# Anthropic (optional)
ANTHROPIC_API_KEY=xxxx
ANTHROPIC_VERSION=2023-06-01
ANTHROPIC_MODEL=claude-sonnet-4-6
MAX_TOKENS=1024

6️⃣ Running the MCP Server
python main.py


FastMCP will start:

MCP tool registry

HTTP server

SSE endpoint (for agents)

7️⃣ Example Tool Output
➕ Add Record
✅ Record Created Successfully

Record ID: A1B2C3
Name: Laptop Purchase
Department: IT
Value: ₹5,000
Status: PENDING

This record is now awaiting approval.

✅ Approve Record
✅ Record Approved Successfully

Record ID: A1B2C3
Status: APPROVED

❌ Error Response
❌ Operation Failed

Reason:
Access denied

Please contact support if the issue persists.

8️⃣ Folder Structure
│── main.py
│── auth.py
│── db.py
│── data_server.py
│── workflow.py
│── calculator.py
│── validators.py
│── client_formatter.py
│── error_formatter.py
│── .env
│── README.md

9️⃣ Enterprise Design Highlights

✅ Role-based security
✅ No credential leakage
✅ Input validation
✅ Audit trails
✅ Lazy AI initialization
✅ Professional UX responses
✅ Agent-safe MCP design

This is how enterprises should connect LLMs to internal systems.

🔮 Future Enhancements

Structured logging (SIEM integration)

Pagination & filtering

REST API gateway

Docker / Kubernetes deployment

Multi-tenant support

Policy-based approval rules