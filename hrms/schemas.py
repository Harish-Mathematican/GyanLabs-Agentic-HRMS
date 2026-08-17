"""
#Gyan Labs HRMS - Pydantic Data Models and Schemas
==================================================
Defines strict type-safe schemas for Employees, Leave Requests,
IT Tickets, Calendar Meetings, and Regional HR Policies (Canada & United States).
"""

from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, Literal, Dict, Any
from datetime import date, datetime, timezone

CountryType = Literal["Canada", "United States"]

# ==========================================
# Employee Schemas
# ==========================================
class EmployeeBase(BaseModel):
    emp_id: str = Field(..., description="Unique employee identifier (e.g. E001)")
    name: str = Field(..., description="Full legal name of the employee")
    manager_id: Optional[str] = Field(None, description="Manager's employee ID, if any")
    email: str = Field(..., description="Official #Gyan Labs email address")
    department: str = Field(default="Engineering", description="Department (AI Research, Product, Engineering, Data, People Ops)")
    designation: str = Field(default="Software Engineer", description="Job title / designation")
    country: CountryType = Field(default="Canada", description="Employment country ('Canada' or 'United States')")
    hub_location: str = Field(default="Toronto, ON", description="Hub city / state / province (e.g. 'Toronto, ON', 'Montreal, QC', 'Seattle, WA', 'San Francisco, CA')")
    joined_date: Optional[date] = Field(default_factory=date.today, description="Date of joining")

    model_config = ConfigDict(from_attributes=True)


class EmployeeCreate(BaseModel):
    emp_id: str = Field(..., description="Unique employee identifier")
    name: str = Field(..., description="Full legal name of the employee")
    manager_id: Optional[str] = Field(None, description="Manager's employee ID (optional)")
    email: str = Field(..., description="Official #Gyan Labs email address")
    department: Optional[str] = Field("Engineering", description="Department (AI Research, Product, Engineering, Data, People Ops)")
    designation: Optional[str] = Field("Software Engineer", description="Job title")
    country: Optional[CountryType] = Field("Canada", description="Employment country ('Canada' or 'United States')")
    hub_location: Optional[str] = Field("Toronto, ON", description="Hub location (e.g. 'Toronto, ON', 'Montreal, QC', 'Seattle, WA', 'San Francisco, CA')")
    joined_date: Optional[date] = Field(default_factory=date.today, description="Date joined")


class EmployeeRead(EmployeeBase):
    pass


# ==========================================
# Leave & PTO Schemas
# ==========================================
LeaveType = Literal["Casual", "Sick", "Earned", "Vacation", "PTO", "Personal", "Floating Holiday", "Mental Health"]

class LeaveBalance(BaseModel):
    emp_id: str = Field(..., description="Employee identifier")
    casual_leave: int = Field(default=5, ge=0, description="Remaining personal / flex days")
    sick_leave: int = Field(default=10, ge=0, description="Remaining sick & mental health days")
    earned_leave: int = Field(default=20, ge=0, description="Remaining vacation / PTO days")
    total_balance: int = Field(..., ge=0, description="Total days remaining across all categories")

    model_config = ConfigDict(from_attributes=True)


class LeaveHistoryItem(BaseModel):
    history_id: int = Field(..., description="Unique leave history record ID")
    emp_id: str = Field(..., description="Employee identifier")
    leave_type: LeaveType = Field(default="Vacation", description="Category of leave")
    leave_date: date = Field(..., description="Specific date of leave taken")
    reason: Optional[str] = Field(None, description="Reason for leave")
    request_id: int = Field(..., description="Group ID for multi-day requests")

    model_config = ConfigDict(from_attributes=True)


class LeaveApplyRequest(BaseModel):
    emp_id: str = Field(..., description="Employee identifier")
    leave_type: LeaveType = Field(default="Vacation", description="Category of leave (Vacation, Sick, Personal, PTO)")
    leave_dates: List[date] = Field(..., min_length=1, description="List of dates for the leave")
    reason: Optional[str] = Field("Personal time off", description="Reason for the leave request")


# ==========================================
# IT Asset & Ticket Schemas
# ==========================================
TicketStatus = Literal["Open", "In Progress", "Resolved", "Closed", "Rejected"]
TicketPriority = Literal["Low", "Medium", "High", "Critical"]

class TicketBase(BaseModel):
    emp_id: str = Field(..., description="Employee identifier who requested the ticket")
    item: str = Field(..., description="Item requested (e.g. MacBook Pro 16\" M3 Max, 4K Monitor, GPU Cloud Access)")
    reason: str = Field(..., description="Business or technical justification for the request")
    priority: TicketPriority = Field(default="Medium", description="Urgency priority")

    model_config = ConfigDict(from_attributes=True)


class TicketCreate(TicketBase):
    pass


class TicketRead(TicketBase):
    ticket_id: str = Field(..., description="Ticket tracking ID, e.g. 'T0001'")
    status: TicketStatus = Field(default="Open", description="Current ticket status")
    resolution_notes: Optional[str] = Field(None, description="IT remarks on ticket resolution")
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), description="Timestamp when created")
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), description="Timestamp when last updated")


class TicketStatusUpdate(BaseModel):
    status: TicketStatus = Field(..., description="New ticket lifecycle status")
    resolution_notes: Optional[str] = Field(None, description="Optional notes regarding the update/resolution")


# ==========================================
# Meeting & Calendar Schemas
# ==========================================
class MeetingBase(BaseModel):
    emp_id: str = Field(..., description="Organizer / primary employee identifier")
    meeting_dt: datetime = Field(..., description="Scheduled date and time of the meeting (ISO format)")
    topic: str = Field(..., description="Topic or title of the meeting")
    attendees: List[str] = Field(default_factory=list, description="List of employee IDs or email addresses attending")
    location_or_link: Optional[str] = Field("Google Meet / Zoom", description="Conference room or virtual link")

    model_config = ConfigDict(from_attributes=True)


class MeetingCreate(MeetingBase):
    pass


class MeetingRead(MeetingBase):
    meeting_id: str = Field(..., description="Generated meeting reference ID")


class MeetingCancelRequest(BaseModel):
    emp_id: str = Field(..., description="Employee identifier")
    meeting_dt: datetime = Field(..., description="Date and time of meeting to cancel")
    topic: Optional[str] = Field(None, description="Optional topic filter if multiple meetings coincide")


# ==========================================
# Policy Knowledge Base Schemas
# ==========================================
class PolicyItem(BaseModel):
    policy_id: str
    title: str
    category: str
    country: Literal["Canada", "United States", "Global"]
    content: str
    last_updated: date
