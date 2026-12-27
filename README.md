# HR assistant: an MCP server with 18 tools

[![Tests](https://github.com/Harish-Mathematican/GyanLabs-Agentic-HRMS/actions/workflows/tests.yml/badge.svg)](https://github.com/Harish-Mathematican/GyanLabs-Agentic-HRMS/actions/workflows/tests.yml)

Ask an AI assistant such as Claude to "onboard Liam Davis as an ML engineer". It uses this server to find the manager, add the employee, raise the laptop request, book the first meeting and prepare the welcome email.

The server uses the [Model Context Protocol](https://modelcontextprotocol.io/) (MCP), a standard way to give AI assistants tools.

> **This is a practice project.** The company, people, policies and records are made up. Data lives in memory, so changes are lost when the server stops.

## How it fits together

```mermaid
flowchart TD
    subgraph ClientLayer ["MCP Client Layer (Claude Desktop / Cursor / IDE)"]
        User["HR Manager / User"]
        Claude["Claude Desktop Assistant"]
        PromptCatalog["Agentic Prompts (@mcp.prompt)"]
    end

    subgraph MCPServer ["#Gyan Labs FastMCP Server (server.py)"]
        Tools["MCP Tools Catalog (18 tools)"]
        FastMCPRuntime["FastMCP Runtime (stdio / sse)"]
    end

    subgraph CoreEngine ["HR parts (hrms/)"]
        Emp["Employee Directory & Org Hierarchy"]
        Leave["Leave & PTO Tracker (Vacation / Sick / Flex)"]
        Ticket["IT Hardware & GPU Compute Requisitions (SLA / Priority)"]
        Meet["Calendar & Meeting Conflict Resolver"]
        Policy["HR Policy Knowledge Base & Checklist Generator"]
        Mailer["Responsive HTML Emailer & Mock Fallback"]
    end

    subgraph Persistence ["Data Layer"]
        Seed["#Gyan Labs Data Seeder (utils.py)"]
        State["State Stores & Audit Logs"]
    end

    User -->|Plain English| Claude
    Claude <-->|JSON-RPC via STDIO| FastMCPRuntime
    PromptCatalog -.-> FastMCPRuntime
    FastMCPRuntime --> Tools
    Tools --> CoreEngine
    CoreEngine --> Persistence
    Mailer -.->|SMTP TLS / Mock Mode| Inbox["Employee Corporate Inbox"]
```

## Run it on Linux

```bash
git clone https://github.com/Harish-Mathematican/GyanLabs-Agentic-HRMS.git
cd GyanLabs-Agentic-HRMS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 test_mcp_server.py
```

The last line tries the main tools and prints `[PASS]` for each. On Ubuntu, if the `venv` line fails, run `sudo apt install python3-venv` first. macOS uses the same commands. On Windows, use `python` and `.venv\Scripts\activate`.

To click through the tools in a browser, run `mcp dev server.py`. It needs Node.js.

## Connect it to an AI assistant

**Claude Code** (from this folder, with the environment active):

```bash
claude mcp add hr-agent -- "$(pwd)/.venv/bin/python" "$(pwd)/server.py"
```

**Claude Desktop:** run `python3 setup_claude_desktop.py`, then restart the app.

Then try:

- `Onboard a new employee named Liam Davis as a Senior ML Engineer in AI Research.`
- `What is Liam Tremblay's leave balance, and does he have open IT requests?`
- `What is the retirement plan for staff in Canada?`

## The tools

| Category | Tool Name | Description |
| :--- | :--- | :--- |
| **Directory** | `add_employee` | Provision new employee with ID and department assignment. |
| | `get_employee_details` | Profile lookup by ID or fuzzy name matching. |
| | `get_manager_details` | Retrieve manager contact and hierarchy. |
| | `get_direct_reports` | Query all subordinates under a manager. |
| | `list_employees_by_department` | Filter company roster by department. |
| **Leave / PTO**| `get_employee_leave_balance` | Breakdown of Vacation PTO, Sick, and Personal/Flex days. |
| | `apply_leave` | Submit multi-day time off with balance deduction. |
| | `get_leave_history` | Audit log of all past leaves. |
| **IT & Assets**| `create_it_ticket` | Raise hardware/cloud compute tickets with SLA priorities. |
| | `update_ticket_status` | Advance ticket (`Open` -> `In Progress` -> `Resolved` -> `Closed`). |
| | `list_it_tickets` | Filter tickets by employee, status, or priority. |
| **Calendar** | `schedule_meeting` | Book meetings with multi-attendee conflict detection. |
| | `get_employee_meetings` | Retrieve sorted schedule for an employee. |
| | `cancel_meeting` | Cancel sync and clear all participant calendars. |
| **Knowledge** | `search_hr_policy` | Search handbook (probation, remote work, RRSP/401k, learning grants). |
| | `generate_onboarding_checklist`| Build tailored 30-day onboarding roadmaps. |
| **Email** | `send_email` | Dispatch general notifications. |
| | `send_branded_welcome_email` | Send rich HTML welcome cards with login details. |

There are also four ready-made prompts: onboarding, offboarding, policy questions and quarterly reviews.

## Email

With no email settings, messages are only written to the log. To send real email, copy `.env.example` to `.env` and fill in both values. Never commit that file.

## Tests

```bash
python3 -m pytest tests -v
```

One test starts the server the way an AI assistant does and checks that all 18 tools are listed.

## Limits

- There is no sign-in. Every caller can use every tool.
- The server does not ask for approval before it changes something. The AI assistant must do that.
- Data is not saved to a database.

## License

[MIT](LICENSE)
