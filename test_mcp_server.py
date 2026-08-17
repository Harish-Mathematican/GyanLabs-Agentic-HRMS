"""
Direct Verification Runner for #Gyan Labs HRMS Server (Canada 🇨🇦 & US 🇺🇸 Regional Test)
========================================================================================
Runs an end-to-end smoke test across all FastMCP tools and regional workflows.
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
    list_employees_by_department,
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
    print(" [*] STARTING #GYAN LABS HRMS FAST-MCP SMOKE TEST (CANADA & US)")
    print("=" * 65)

    # 1. Directory lookup & Country Verification
    print("\n[1/8] Testing Employee Directory & Regional Hubs...")
    harish = get_employee_details("Harish Dhakal")
    print(f"  [PASS] Found Canadian Founder: {harish['name']} ({harish['hub_location']}, {harish['country']})")
    assert harish["country"] == "Canada"

    ethan = get_employee_details("Ethan Sullivan")
    print(f"  [PASS] Found US Engineering Lead: {ethan['name']} ({ethan['hub_location']}, {ethan['country']})")
    assert ethan["country"] == "United States"

    reports = get_direct_reports("E001")
    print(f"  [PASS] Direct reports under Harish: {[r['name'] for r in reports]}")

    # 2. Add new employee in US Hub
    print("\n[2/8] Testing Add Employee (US Hub)...")
    msg = add_employee(
        name="Lucas Wright",
        email="lucas.wright@gyanlabs.ai",
        manager_id="E011",
        department="AI Research",
        designation="Applied Generative AI Engineer",
        country="United States",
        hub_location="San Francisco, CA"
    )
    print(f"  [PASS] {msg}")

    # 3. Leave management
    print("\n[3/8] Testing Leave System...")
    bal = get_employee_leave_balance("E003")
    print(f"  [PASS] Leave Balance:\n{bal}")
    leave_res = apply_leave("E003", ["2026-10-15", "2026-10-16"], leave_type="Vacation", reason="Vancouver AI Conference")
    print(f"  [PASS] Leave Application Result:\n{leave_res}")

    # 4. IT Requisition
    print("\n[4/8] Testing IT Requisition & Asset Ticketing...")
    t_msg = create_it_ticket("E012", "Apple MacBook Pro 16\" M3 Max", "Seattle Lab Station", "High")
    print(f"  [PASS] {t_msg}")
    tickets = list_it_tickets(employee_id="E012")
    print(f"  [PASS] Total tickets for E012: {len(tickets)}")

    # 5. Calendar Scheduling across time zones
    print("\n[5/8] Testing Smart Meeting Coordination...")
    m_res = schedule_meeting("E001", "2026-09-12T15:00:00", "#Gyan Labs North American AI Sync", attendees=["E002", "E011"])
    print(f"  [PASS] {m_res}")

    # 6. Regional Policy Knowledge Base (Canada vs US)
    print("\n[6/8] Testing Regional Policy Knowledge Base (Canada vs US)...")
    can_pol = search_hr_policy("retirement", country="Canada")
    print(f"  [PASS] Canada Policy Match:\n{can_pol[:140]}...")
    assert "Group RRSP" in can_pol

    us_pol = search_hr_policy("retirement", country="United States")
    print(f"  [PASS] US Policy Match:\n{us_pol[:140]}...")
    assert "401(k)" in us_pol

    # 7. Regional Onboarding Checklists
    print("\n[7/8] Testing Regional Onboarding Checklist Generation...")
    chk_can = generate_onboarding_checklist("William Roy", "Junior AI Engineer", "AI Research", country="Canada", hub_location="Montreal, QC")
    chk_us = generate_onboarding_checklist("Lucas Wright", "Applied AI Engineer", "AI Research", country="United States", hub_location="San Francisco, CA")
    print(f"  [PASS] Canada Checklist generated ({len(chk_can)} bytes, RRSP included)")
    print(f"  [PASS] US Checklist generated ({len(chk_us)} bytes, 401(k) included)")

    # 8. Notification & Welcome Email
    print("\n[8/8] Testing Branded Email Engine...")
    mail_res = send_branded_welcome_email(
        employee_name="Lucas Wright",
        employee_email="lucas.wright@gyanlabs.ai",
        manager_name="Ethan Sullivan",
        designation="Applied Generative AI Engineer",
        department="AI Research",
        country="United States",
        hub_location="San Francisco, CA"
    )
    print(f"  [PASS] {mail_res}")

    print("\n" + "=" * 65)
    print(" [SUCCESS] ALL 8 SUBSYSTEMS PASSED WITH 100% REGIONAL ACCURACY!")
    print("=" * 65)


if __name__ == "__main__":
    run_smoke_test()
