"""
Unit Test Suite for #Gyan Labs HRMS Services (North American Tech Roster)
========================================================================
Tests Employee Directory, Leave Manager, Meeting Scheduler,
IT Ticket Lifecycle, Policy Engine, and Mock Emailer.
"""

import pytest
from datetime import date, datetime, timedelta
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
from emails import EmailSender
from utils import seed_services


@pytest.fixture
def fresh_hrms():
    em = EmployeeManager()
    lm = LeaveManager()
    mm = MeetingManager()
    tm = TicketManager()
    pm = PolicyManager()
    seed_services(em, lm, mm, tm, pm)
    return em, lm, mm, tm, pm


def test_seed_services(fresh_hrms):
    em, lm, mm, tm, pm = fresh_hrms
    assert len(em.employees) >= 15
    assert "E001" in em.employees
    assert em.employees["E001"]["name"] == "Harish Dhakal"
    assert em.employees["E002"]["name"] == "Émilie Bouchard"
    assert em.employees["E003"]["name"] == "Liam Tremblay"


def test_add_and_search_employee(fresh_hrms):
    em, _, _, _, _ = fresh_hrms
    new_id = em.get_next_emp_id()
    emp = EmployeeCreate(
        emp_id=new_id,
        name="William Roy",
        email="william.roy@gyanlabs.ai",
        manager_id="E001",
        department="AI Research",
        designation="Junior AI Engineer"
    )
    em.add_employee(emp)
    assert new_id in em.employees

    # Search by name
    results = em.search_employee_by_name("William Roy")
    assert new_id in results

    # Get details
    details = em.get_employee_details(new_id)
    assert details["name"] == "William Roy"
    assert details["manager_name"] == "Harish Dhakal"


def test_leave_management(fresh_hrms):
    _, lm, _, _, _ = fresh_hrms
    balance_msg = lm.get_leave_balance("E003")
    assert "Leave Balance for E003" in balance_msg

    # Apply leave
    today = date.today()
    req = LeaveApplyRequest(
        emp_id="E003",
        leave_type="Vacation",
        leave_dates=[today + timedelta(days=20), today + timedelta(days=21)],
        reason="Banff / Whistler Vacation"
    )
    result = lm.apply_leave(req)
    assert "Leave approved" in result


def test_meeting_scheduling_and_conflicts(fresh_hrms):
    _, _, mm, _, _ = fresh_hrms
    future_dt = datetime.now() + timedelta(days=30)
    req = MeetingCreate(
        emp_id="E001",
        meeting_dt=future_dt,
        topic="#Gyan Labs Montreal & Toronto AI Strategy Review",
        attendees=["E002", "E003"]
    )
    msg = mm.schedule_meeting(req)
    assert "scheduled successfully" in msg

    # Test conflict detection
    with pytest.raises(ValueError, match="Scheduling Conflict"):
        mm.schedule_meeting(req)


def test_ticket_lifecycle(fresh_hrms):
    _, _, _, tm, _ = fresh_hrms
    req = TicketCreate(
        emp_id="E004",
        item="NVIDIA H100 GPU Cloud Instance",
        reason="Agentic model fine-tuning benchmark",
        priority="Critical"
    )
    create_msg = tm.create_ticket(req)
    assert "Ticket [GL-T" in create_msg

    # Find created ticket
    tickets = tm.list_tickets(employee_id="E004", priority="Critical")
    assert len(tickets) > 0
    t_id = tickets[-1]["ticket_id"]

    # Update status
    update_msg = tm.update_ticket_status(
        TicketStatusUpdate(status="In Progress", resolution_notes="GPU cluster provisioned in Montreal data center"),
        t_id
    )
    assert "In Progress" in update_msg


def test_policy_manager(fresh_hrms):
    _, _, _, _, pm = fresh_hrms
    res = pm.search_policy("probation")
    assert "Probation" in res

    checklist = pm.generate_onboarding_checklist("Chloe Gagnon", "LLM Alignment Engineer", "AI Research")
    assert "#Gyan Labs Onboarding Roadmap" in checklist


def test_email_sender_mock_mode():
    sender = EmailSender(mock_mode=True)
    res = sender.send_email(
        subject="Test Onboarding",
        body="Welcome to #Gyan Labs",
        to_emails=["test@gyanlabs.ai"]
    )
    assert "Email simulated successfully" in res
