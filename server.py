"""
Gyan Labs - Agentic HRMS Model Context Protocol (MCP) Server
============================================================
FastMCP Server exposing 20+ autonomous tools and workflows for Claude Desktop,
Cursor, and AI Agents to manage the complete employee lifecycle, leave balances,
IT asset requisitions, calendar meetings, and company policies.

DISCLAIMER:
This codebase and simulated company profiles ("Gyan Labs / HashGyan") are created
exclusively for educational, learning, and open-source portfolio demonstration purposes.
All employee records, emails, and data are entirely synthetic.
"""

import os
from typing import List, Dict, Optional, Any
from datetime import datetime, date
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    from fastmcp import FastMCP
from emails import EmailSender
from hrms import (
    EmployeeManager,
    LeaveManager,
    MeetingManager,
    TicketManager,
    PolicyManager,
    EmployeeCreate,
    LeaveApplyRequest,
    MeetingCreate,
    MeetingCancelRequest,
    TicketCreate,
    TicketStatusUpdate
)
from utils import seed_services

# Initialize Core Services
employee_manager = EmployeeManager()
leave_manager = LeaveManager()
meeting_manager = MeetingManager()
ticket_manager = TicketManager()
policy_manager = PolicyManager()

# Seed with Gyan Labs data
seed_services(employee_manager, leave_manager, meeting_manager, ticket_manager, policy_manager)

# Initialize Notification Engine
emailer = EmailSender(
    smtp_server="smtp.gmail.com",
    port=587,
    username=os.getenv("GYAN_EMAIL") or os.getenv("CB_EMAIL"),
    password=os.getenv("GYAN_EMAIL_PWD") or os.getenv("CB_EMAIL_PWD"),
    use_tls=True
)

# Initialize FastMCP Server Instance
mcp = FastMCP(
    "gyanlabs-hr-agent"
)


# =====================================================================
# 1. EMPLOYEE & ORG DIRECTORY TOOLS
# =====================================================================

@mcp.tool()
def add_employee(
    name: str,
    email: str,
    manager_id: Optional[str] = None,
    department: str = "Engineering",
    designation: str = "Software Engineer"
) -> str:
    """
    Add a new employee to the Gyan Labs HRMS directory.
    :param name: Full name of the employee
    :param email: Official email address (e.g. name@gyanlabs.ai)
    :param manager_id: Reporting manager's employee ID (e.g. E001)
    :param department: Department name (e.g. AI Research, Engineering, Product, Ops)
    :param designation: Job title (e.g. ML Engineer, AI Researcher)
    :return: Confirmation message with the generated Employee ID
    """
    new_id = employee_manager.get_next_emp_id()
    emp = EmployeeCreate(
        emp_id=new_id,
        name=name,
        email=email,
        manager_id=manager_id,
        department=department,
        designation=designation
    )
    employee_manager.add_employee(emp)
    return f"Employee '{name}' added successfully to Gyan Labs directory with ID [{new_id}] in {department} department."


@mcp.tool()
def get_employee_details(name_or_id: str) -> Dict[str, Any]:
    """
    Look up detailed employee profile by ID or full/partial name.
    :param name_or_id: Employee ID (e.g. 'E003') or employee name
    :return: Complete employee profile details including reporting manager
    """
    if name_or_id.upper() in employee_manager.employees:
        return employee_manager.get_employee_details(name_or_id.upper())

    # Fuzzy search by name
    matches = employee_manager.search_employee_by_name(name_or_id)
    if not matches:
        raise ValueError(f"No Gyan Labs employee found matching name or ID '{name_or_id}'.")

    return employee_manager.get_employee_details(matches[0])


@mcp.tool()
def get_manager_details(emp_id: str) -> str:
    """
    Get the reporting manager's information for a given employee ID.
    :param emp_id: Employee ID (e.g. 'E004')
    :return: Manager's ID, full name, role, and email
    """
    return employee_manager.get_manager(emp_id.upper())


@mcp.tool()
def get_direct_reports(manager_id: str) -> List[Dict[str, str]]:
    """
    List all team members directly reporting to a manager ID.
    :param manager_id: Manager's employee ID (e.g. 'E001')
    :return: List of direct reports with IDs, names, designations, and emails
    """
    return employee_manager.get_direct_reports(manager_id.upper())


@mcp.tool()
def list_employees_by_department(department: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    List employees across the company or filtered by a specific department.
    :param department: Optional department filter (e.g. 'AI Research', 'Engineering', 'Product')
    :return: List of employee records
    """
    return employee_manager.get_all_employees(department)


# =====================================================================
# 2. LEAVE & TIME-OFF (PTO) TOOLS
# =====================================================================

@mcp.tool()
def get_employee_leave_balance(emp_id: str) -> str:
    """
    Get detailed breakdown of remaining leave balance (Casual, Sick, Earned/PTO).
    :param emp_id: Employee ID (e.g. 'E004')
    :return: Formatted leave balance breakdown
    """
    return leave_manager.get_leave_balance(emp_id.upper())


@mcp.tool()
def apply_leave(emp_id: str, leave_dates: List[str], leave_type: str = "Casual", reason: str = "Personal") -> str:
    """
    Submit a leave application for one or multiple dates.
    :param emp_id: Employee ID (e.g. 'E004')
    :param leave_dates: List of dates in YYYY-MM-DD format (e.g. ['2026-09-01', '2026-09-02'])
    :param leave_type: Category ('Casual', 'Sick', 'Earned')
    :param reason: Reason for time off
    :return: Confirmation of leave deduction and approval status
    """
    parsed_dates = [date.fromisoformat(d) for d in leave_dates]
    req = LeaveApplyRequest(
        emp_id=emp_id.upper(),
        leave_type=leave_type,
        leave_dates=parsed_dates,
        reason=reason
    )
    return leave_manager.apply_leave(req)


@mcp.tool()
def get_leave_history(emp_id: str) -> str:
    """
    Get chronological log of all historical leaves taken by an employee.
    :param emp_id: Employee ID (e.g. 'E004')
    :return: Formatted list of previous leaves
    """
    return leave_manager.get_leave_history(emp_id.upper())


# =====================================================================
# 3. IT ASSETS & REQUISITION TICKETING TOOLS
# =====================================================================

@mcp.tool()
def create_it_ticket(emp_id: str, item: str, reason: str, priority: str = "Medium") -> str:
    """
    Raise an IT equipment, hardware, or cloud compute requisition ticket.
    :param emp_id: Employee ID requesting the asset
    :param item: Hardware/software item (e.g. 'MacBook Pro M3 Max', 'Cloud GPU Cluster', '4K Monitor')
    :param reason: Technical or business justification
    :param priority: Priority level ('Low', 'Medium', 'High', 'Critical')
    :return: Confirmation with ticket ID
    """
    req = TicketCreate(
        emp_id=emp_id.upper(),
        item=item,
        reason=reason,
        priority=priority
    )
    return ticket_manager.create_ticket(req)


@mcp.tool()
def update_ticket_status(ticket_id: str, status: str, resolution_notes: Optional[str] = None) -> str:
    """
    Update the lifecycle status of an IT ticket.
    :param ticket_id: Ticket ID (e.g. 'GL-T0101')
    :param status: New status ('Open', 'In Progress', 'Resolved', 'Closed', 'Rejected')
    :param resolution_notes: Optional remarks or tracking numbers
    :return: Confirmation message
    """
    req = TicketStatusUpdate(status=status, resolution_notes=resolution_notes)
    return ticket_manager.update_ticket_status(req, ticket_id)


@mcp.tool()
def list_it_tickets(
    employee_id: Optional[str] = None,
    status: Optional[str] = None,
    priority: Optional[str] = None
) -> List[Dict[str, Any]]:
    """
    List and filter IT requisition tickets.
    :param employee_id: Optional filter by employee ID
    :param status: Optional filter by status ('Open', 'In Progress', 'Resolved', 'Closed')
    :param priority: Optional filter by priority ('Low', 'Medium', 'High', 'Critical')
    :return: List of tickets matching criteria
    """
    return ticket_manager.list_tickets(employee_id=employee_id, status=status, priority=priority)


# =====================================================================
# 4. CALENDAR & MEETING COORDINATION TOOLS
# =====================================================================

@mcp.tool()
def schedule_meeting(
    employee_id: str,
    meeting_datetime_iso: str,
    topic: str,
    attendees: Optional[List[str]] = None,
    location_or_link: Optional[str] = "Google Meet (Gyan Labs Workspace)"
) -> str:
    """
    Schedule a meeting with conflict detection for all participants.
    :param employee_id: Organizer employee ID (e.g. 'E001')
    :param meeting_datetime_iso: Datetime string in ISO format (e.g. '2026-09-05T14:00:00')
    :param topic: Subject or agenda of the meeting
    :param attendees: Optional list of other employee IDs or emails attending
    :param location_or_link: Conference room name or virtual meeting link
    :return: Confirmation message with meeting reference ID
    """
    dt = datetime.fromisoformat(meeting_datetime_iso)
    req = MeetingCreate(
        emp_id=employee_id.upper(),
        meeting_dt=dt,
        topic=topic,
        attendees=attendees or [],
        location_or_link=location_or_link
    )
    return meeting_manager.schedule_meeting(req)


@mcp.tool()
def get_employee_meetings(employee_id: str) -> List[Dict[str, Any]]:
    """
    Get all upcoming and scheduled meetings for an employee.
    :param employee_id: Employee ID (e.g. 'E003')
    :return: List of scheduled meetings sorted chronologically
    """
    return meeting_manager.get_meetings(employee_id.upper())


@mcp.tool()
def cancel_meeting(employee_id: str, meeting_datetime_iso: str, topic: Optional[str] = None) -> str:
    """
    Cancel a scheduled meeting across organizer and all attendee calendars.
    :param employee_id: Employee ID who organized or is attending the meeting
    :param meeting_datetime_iso: Datetime string in ISO format (e.g. '2026-09-05T14:00:00')
    :param topic: Optional topic filter to distinguish coincident meetings
    :return: Cancellation confirmation
    """
    dt = datetime.fromisoformat(meeting_datetime_iso)
    req = MeetingCancelRequest(
        emp_id=employee_id.upper(),
        meeting_dt=dt,
        topic=topic
    )
    return meeting_manager.cancel_meeting(req)


# =====================================================================
# 5. HR POLICY & KNOWLEDGE BASE TOOLS
# =====================================================================

@mcp.tool()
def search_hr_policy(query: str) -> str:
    """
    Search Gyan Labs HR policy handbook (leaves, probation, hybrid work, equipment stipend, benefits).
    :param query: Keyword or topic to search (e.g. 'probation', 'remote', 'learning budget')
    :return: Policy documentation matching the query
    """
    return policy_manager.search_policy(query)


@mcp.tool()
def generate_onboarding_checklist(employee_name: str, designation: str, department: str) -> str:
    """
    Generate an end-to-end 30-day onboarding checklist customized for a new hire's role.
    :param employee_name: Full name of the new hire
    :param designation: Role (e.g. 'Senior AI Research Engineer')
    :param department: Department (e.g. 'AI Research')
    :return: Markdown checklist roadmap
    """
    return policy_manager.generate_onboarding_checklist(employee_name, designation, department)


# =====================================================================
# 6. EMAIL & NOTIFICATION TOOLS
# =====================================================================

@mcp.tool()
def send_email(
    to_emails: List[str],
    subject: str,
    body: str,
    is_html: bool = False
) -> str:
    """
    Send an email notification via Gyan Labs SMTP dispatcher (with Mock fallback).
    :param to_emails: List of recipient email addresses
    :param subject: Email subject line
    :param body: Email text or HTML content
    :param is_html: Set to True if body contains HTML markup
    :return: Delivery status message
    """
    return emailer.send_email(
        subject=subject,
        body=body,
        to_emails=to_emails,
        from_email=emailer.username or "notifications@gyanlabs.ai",
        html=is_html
    )


@mcp.tool()
def send_branded_welcome_email(
    employee_name: str,
    employee_email: str,
    manager_name: str,
    designation: str,
    department: str
) -> str:
    """
    Send a beautifully formatted Gyan Labs onboarding email with initial credentials and links.
    :param employee_name: New employee name
    :param employee_email: Assigned corporate email (e.g. first.last@gyanlabs.ai)
    :param manager_name: Reporting manager's name
    :param designation: Job title
    :param department: Department
    :return: Confirmation status
    """
    body_content = f"""
    <p>Dear <strong>{employee_name}</strong>,</p>
    <p>Welcome to <strong>Gyan Labs (HashGyan Technologies)</strong>! We are thrilled to welcome you as our new <strong>{designation}</strong> in the <strong>{department}</strong> team.</p>
    
    <div style="background-color: #f8fafc; border-left: 4px solid #38bdf8; padding: 15px; margin: 20px 0; border-radius: 4px;">
        <h3 style="margin-top: 0; color: #0f172a;">Your Account Information</h3>
        <p style="margin: 5px 0;"><strong>Corporate Email:</strong> {employee_email}</p>
        <p style="margin: 5px 0;"><strong>Reporting Manager:</strong> {manager_name}</p>
        <p style="margin: 5px 0;"><strong>First Day Access:</strong> Check your personal inbox for temporary single sign-on (SSO) credentials.</p>
    </div>

    <p>Your hardware and workstation tickets have been submitted to IT, and an introductory sync with your manager has been scheduled.</p>
    <p>Best regards,<br><strong>Gyan Labs People Operations Team</strong></p>
    """
    html_email = emailer.generate_branded_html(
        title="Welcome to Gyan Labs",
        headline=f"Welcome aboard, {employee_name}!",
        message_body=body_content,
        action_url="https://gyanlabs.ai/onboarding",
        action_text="Access Employee Portal"
    )

    return emailer.send_email(
        subject=f"Welcome to Gyan Labs - {employee_name}!",
        body=html_email,
        to_emails=[employee_email],
        html=True
    )


# =====================================================================
# 7. AGENTIC PROMPTS & MULTI-STEP WORKFLOWS
# =====================================================================

@mcp.prompt("onboard_new_employee")
def prompt_onboard_new_employee(employee_name: str, manager_name: str, designation: str = "AI Engineer", department: str = "AI Research"):
    """
    Full autonomous workflow to onboard a new employee into #Gyan Labs.
    """
    return f"""You are the autonomous HR Orchestrator for #Gyan Labs.
Please execute the comprehensive onboarding process for the following new hire:
- Full Name: {employee_name}
- Designation: {designation}
- Department: {department}
- Reporting Manager: {manager_name}

Follow this exact step-by-step workflow:
1. Lookup the manager's details using `get_employee_details(name_or_id="{manager_name}")` to obtain their Manager ID and email.
2. Generate an official email address format: `{employee_name.lower().replace(' ', '.')}@gyanlabs.ai`.
3. Add the employee to the HRMS directory using `add_employee`.
4. Generate the 30-day onboarding checklist using `generate_onboarding_checklist`.
5. Dispatch the branded welcome email using `send_branded_welcome_email`.
6. Raise IT requisition tickets for developer equipment (e.g. MacBook Pro M3 Max, Cloud GPU cluster access) using `create_it_ticket`.
7. Schedule an introductory 1:1 onboarding meeting between the new employee and their manager within the next 3 business days using `schedule_meeting`.
8. Provide a final summary table of all actions completed with IDs, links, and confirmations.
"""


@mcp.prompt("offboard_employee")
def prompt_offboard_employee(employee_name: str, reason: str = "Voluntary Resignation"):
    """
    Autonomous workflow to execute graceful employee offboarding and asset reclamation.
    """
    return f"""You are the HR and IT Security Orchestrator for Gyan Labs.
Please execute the offboarding workflow for:
- Employee Name: {employee_name}
- Offboarding Reason: {reason}

Steps to follow:
1. Lookup employee details and manager using `get_employee_details`.
2. Retrieve any outstanding IT assets and open tickets using `list_it_tickets`.
3. Check remaining leave balance and compute final leave encashment entitlement using `get_employee_leave_balance`.
4. Schedule an Exit Interview meeting with the HR Director and Manager using `schedule_meeting`.
5. Send a formal offboarding notification email to the employee and IT security team.
6. Provide a complete departure checklist and asset handover status report.
"""


@mcp.prompt("conduct_quarterly_performance_review")
def prompt_quarterly_review(manager_name: str, quarter: str = "Q3 2026"):
    """
    Autonomous workflow to organize team quarterly reviews and 1:1 evaluation sessions.
    """
    return f"""You are the Gyan Labs People & Culture AI Assistant.
Orchestrate the {quarter} Performance Review cycle for manager: {manager_name}.

Steps to follow:
1. Find manager's employee profile using `get_employee_details`.
2. Retrieve all direct reports under this manager using `get_direct_reports`.
3. Query each direct report's projects and past meeting logs.
4. Schedule individual 45-minute 1:1 review sessions with each report over the upcoming sprint using `schedule_meeting`.
5. Send calendar invites and review guidelines to all team members using `send_email`.
6. Output the finalized review calendar schedule.
"""


# =====================================================================
# SERVER RUNNER
# =====================================================================

if __name__ == "__main__":
    # Runs standard IO transport for Claude Desktop / Cursor MCP clients
    mcp.run(transport="stdio")
