"""
Gyan Labs Enterprise HRMS Module
================================
Exports all managers and schemas for FastMCP Agent consumption.
"""

from hrms.schemas import (
    EmployeeBase,
    EmployeeCreate,
    EmployeeRead,
    LeaveBalance,
    LeaveHistoryItem,
    LeaveApplyRequest,
    MeetingBase,
    MeetingCreate,
    MeetingRead,
    MeetingCancelRequest,
    TicketBase,
    TicketCreate,
    TicketRead,
    TicketStatusUpdate,
    PolicyItem
)

from hrms.employee_manager import EmployeeManager
from hrms.leave_manager import LeaveManager
from hrms.meeting_manager import MeetingManager
from hrms.ticket_manager import TicketManager
from hrms.policy_manager import PolicyManager

__all__ = [
    "EmployeeBase",
    "EmployeeCreate",
    "EmployeeRead",
    "LeaveBalance",
    "LeaveHistoryItem",
    "LeaveApplyRequest",
    "MeetingBase",
    "MeetingCreate",
    "MeetingRead",
    "MeetingCancelRequest",
    "TicketBase",
    "TicketCreate",
    "TicketRead",
    "TicketStatusUpdate",
    "PolicyItem",
    "EmployeeManager",
    "LeaveManager",
    "MeetingManager",
    "TicketManager",
    "PolicyManager"
]
