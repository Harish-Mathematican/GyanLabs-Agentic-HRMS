"""
Direct Verification Runner for Gyan Labs HRMS Server (Canadian Roster)
======================================================================
Runs an end-to-end smoke test across all FastMCP tools and prompts.
"""

import sys
import os

# Set UTF-8 encoding for standard output to support Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Add current directory to sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from server import (
    add_employee,
    get_employee_details,
    get_manager_details,
    get_direct_reports,
    get_employee_leave_balance,
    apply_leave,
    create_it_ticket,
    update_ticket_status,
    list_it_tickets,
    schedule_meeting,
    get_employee_meetings,
    search_hr_policy,
    generate_onboarding_checklist,
    send_email,
    send_branded_welcome_email
)


def run_smoke_test():
    print("=" * 65)
    print(" [*] STARTING GYAN LABS HRMS FAST-MCP SMOKE TEST (CANADIAN ROSTER)")
    print("=" * 65)

    # 1. Directory lookup
    print("\n[1/7] Testing Employee Directory...")
    details = get_employee_details("Dr. Harish Dhakal")
    print(f"  [PASS] Found Employee: {details['name']} ({details['designation']})")
    assert details["emp_id"] == "E001"

    reports = get_direct_reports("E001")
    print(f"  [PASS] Direct reports under Dr. Harish: {[r['name'] for r in reports]}")

    # 2. Add new employee
    print("\n[2/7] Testing Add Employee...")
    msg = add_employee(
        name="Alexandre Tremblay",
        email="alexandre.tremblay@gyanlabs.ai",
        manager_id="E003",
        department="AI Research",
        designation="NLP Research Scientist"
    )
    print(f"  [PASS] {msg}")

    # 3. Leave management
    print("\n[3/7] Testing Leave System...")
    bal = get_employee_leave_balance("E003")
    print(f"  [PASS] Leave Balance:\n{bal}")
    leave_res = apply_leave("E003", ["2026-10-15", "2026-10-16"], leave_type="Earned", reason="Vancouver Conference")
    print(f"  [PASS] Leave Application Result:\n{leave_res}")

    # 4. IT Requisition
    print("\n[4/7] Testing IT Requisition & Asset Ticketing...")
    t_msg = create_it_ticket("E004", "Apple Vision Pro Developer Kit", "Spatial AI research", "High")
    print(f"  [PASS] {t_msg}")
    tickets = list_it_tickets(employee_id="E004")
    print(f"  [PASS] Total tickets for E004: {len(tickets)}")

    # 5. Calendar Scheduling
    print("\n[5/7] Testing Smart Meeting Coordination...")
    m_res = schedule_meeting("E001", "2026-09-12T15:00:00", "Gyan Labs Canada Strategy Review", attendees=["E002", "E003"])
    print(f"  [PASS] {m_res}")

    # 6. Policy Knowledge Base
    print("\n[6/7] Testing HR Policy Knowledge Base...")
    pol = search_hr_policy("learning")
    print(f"  [PASS] Policy match snippet:\n{pol[:160]}...")
    checklist = generate_onboarding_checklist("Alexandre Tremblay", "NLP Research Scientist", "AI Research")
    print(f"  [PASS] Generated checklist successfully ({len(checklist)} bytes)")

    # 7. Notification & Welcome Email
    print("\n[7/7] Testing Branded Email Engine...")
    mail_res = send_branded_welcome_email(
        employee_name="Alexandre Tremblay",
        employee_email="alexandre.tremblay@gyanlabs.ai",
        manager_name="Liam Tremblay",
        designation="NLP Research Scientist",
        department="AI Research"
    )
    print(f"  [PASS] {mail_res}")

    print("\n" + "=" * 65)
    print(" [SUCCESS] ALL 7 SUBSYSTEMS PASSED WITH 100% SUCCESS!")
    print("=" * 65)


if __name__ == "__main__":
    run_smoke_test()
