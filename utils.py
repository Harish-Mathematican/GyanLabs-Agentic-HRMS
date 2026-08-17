"""
Gyan Labs HRMS - Seed Services & Data Generator
===============================================
Populates employee directories, manager hierarchies, multi-category leave balances,
scheduled calendar syncs, and IT requisition tickets for Gyan Labs / HashGyan.
"""

from typing import Dict, List, Any
from datetime import date, datetime, timedelta, timezone
import random
from hrms import EmployeeManager, LeaveManager, MeetingManager, TicketManager, PolicyManager


def seed_services(
    employee_manager: EmployeeManager,
    leave_manager: LeaveManager,
    meeting_manager: MeetingManager,
    ticket_manager: TicketManager,
    policy_manager: PolicyManager = None
) -> Dict[str, int]:
    """
    Seeds all HRMS managers with coherent Gyan Labs enterprise data.
    """

    employees_data = [
        # --- Executive Leadership & Founders ---
        {
            "emp_id": "E001",
            "name": "Dr. Harish K.",
            "manager_id": None,
            "email": "harish@gyanlabs.ai",
            "department": "Executive",
            "designation": "Chief Technology Officer & Co-Founder"
        },
        {
            "emp_id": "E002",
            "name": "Ananya Sharma",
            "manager_id": None,
            "email": "ananya.sharma@gyanlabs.ai",
            "department": "Executive",
            "designation": "Head of AI Research & Product"
        },

        # --- AI Research & LLM Engineering (under Harish) ---
        {
            "emp_id": "E003",
            "name": "Vikram Adithya",
            "manager_id": "E001",
            "email": "vikram.adithya@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Principal AI Systems Architect"
        },
        {
            "emp_id": "E004",
            "name": "Priya Nair",
            "manager_id": "E003",
            "email": "priya.nair@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Senior Generative AI & Agentic Systems Engineer"
        },
        {
            "emp_id": "E005",
            "name": "Rohan Deshmukh",
            "manager_id": "E003",
            "email": "rohan.deshmukh@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Machine Learning Research Engineer"
        },

        # --- Product, Platform & Cloud Infrastructure (under Ananya) ---
        {
            "emp_id": "E006",
            "name": "Deepak Patel",
            "manager_id": "E002",
            "email": "deepak.patel@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Staff Cloud & MLOps Infrastructure Lead"
        },
        {
            "emp_id": "E007",
            "name": "Sneha Sen",
            "manager_id": "E006",
            "email": "sneha.sen@gyanlabs.ai",
            "department": "Product",
            "designation": "Senior Product Manager - Agentic Platforms"
        },
        {
            "emp_id": "E008",
            "name": "Karthik Raja",
            "manager_id": "E006",
            "email": "karthik.raja@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Senior Fullstack & Developer Experience Engineer"
        },
    ]

    # 1. Populate Employee Manager
    for emp in employees_data:
        emp_id = emp["emp_id"]
        employee_manager.employees[emp_id] = emp
        employee_manager.manager_map[emp_id] = emp["manager_id"]

    # 2. Populate Leave Manager with realistic history and balanced pools
    current_date = date.today()
    request_id_counter = 101

    for emp in employees_data:
        emp_id = emp["emp_id"]
        # Custom realistic balances
        leave_manager.employee_leaves[emp_id]["casual"] = random.randint(8, 12)
        leave_manager.employee_leaves[emp_id]["sick"] = random.randint(7, 10)
        leave_manager.employee_leaves[emp_id]["earned"] = random.randint(10, 15)

        # Seed 2-4 past leave history events
        num_leaves = random.randint(2, 4)
        for _ in range(num_leaves):
            days_ago = random.randint(10, 120)
            leave_date = current_date - timedelta(days=days_ago)
            category = random.choice(["Casual", "Sick", "Earned"])
            reasons = {
                "Casual": "Family event and personal travel",
                "Sick": "Viral fever recovery",
                "Earned": "Vacation and relaxation"
            }

            history_entry = {
                "history_id": len(leave_manager.employee_leaves[emp_id]["history"]) + 1,
                "emp_id": emp_id,
                "leave_type": category,
                "leave_date": leave_date,
                "reason": reasons.get(category, "Personal"),
                "request_id": request_id_counter
            }
            leave_manager.employee_leaves[emp_id]["history"].append(history_entry)
            request_id_counter += 1

    # 3. Populate Calendar & Meeting Manager
    meeting_topics = [
        "Weekly Agentic AI Architecture Sync",
        "MCP Server Integration & Performance Review",
        "Quarterly Roadmap Planning",
        "1:1 Bi-weekly Mentorship & Progress Sync",
        "Production Incident Post-Mortem & Safeguards",
        "Model Context Protocol (MCP) Design Discussion"
    ]
    locations = [
        "Google Meet - AI Room",
        "Conference Room Horizon (Floor 4)",
        "Zoom Meeting Room Alpha",
        "HashGyan Command Center"
    ]

    for emp in employees_data:
        emp_id = emp["emp_id"]
        num_meetings = random.randint(2, 4)
        for i in range(num_meetings):
            # Scheduled over the next 14 days
            meeting_day = current_date + timedelta(days=random.randint(1, 14))
            hour = random.choice([10, 11, 14, 15, 16])
            dt = datetime(meeting_day.year, meeting_day.month, meeting_day.day, hour, 0, 0)
            dt_iso = dt.isoformat()

            # Select 1-2 colleagues as attendees
            peer_ids = [e["emp_id"] for e in employees_data if e["emp_id"] != emp_id]
            attendees = random.sample(peer_ids, random.randint(1, 2))

            meeting_id = f"M{meeting_manager._meeting_counter:04d}"
            meeting_manager._meeting_counter += 1

            record = {
                "meeting_id": meeting_id,
                "datetime": dt_iso,
                "topic": random.choice(meeting_topics),
                "organizer": emp_id,
                "attendees": attendees,
                "location_or_link": random.choice(locations)
            }
            meeting_manager.meetings[emp_id].append(record)

    # 4. Populate IT Equipment & Requisition Tickets
    ticket_catalog = [
        ("Apple MacBook Pro 16\" M3 Max (64GB RAM)", "Primary Developer Machine for AI Fine-Tuning", "High"),
        ("Dell UltraSharp 32\" 4K USB-C Hub Monitor", "Dual-Monitor Workspace Setup", "Medium"),
        ("Cloud GPU Instance Cluster Access (8x H100)", "Distributed Model Training & Evaluation", "Critical"),
        ("Logitech MX Master 3S + Mechanical Keyboard", "Ergonomic Peripherals Requisition", "Low"),
        ("YubiKey 5C NFC Enterprise Security Key", "Two-Factor Zero-Trust Access Token", "High"),
        ("JetBrains All Products / Cursor AI Enterprise License", "Core IDE & Agentic Developer Workflow", "Medium")
    ]

    num_tickets = random.randint(10, 16)
    for _ in range(num_tickets):
        emp = random.choice(employees_data)
        item, reason, priority = random.choice(ticket_catalog)
        ticket_id = f"GL-T{ticket_manager._next_id:04d}"
        status = random.choice(["Open", "In Progress", "Resolved", "Closed"])

        t = {
            "ticket_id": ticket_id,
            "emp_id": emp["emp_id"],
            "item": item,
            "reason": reason,
            "priority": priority,
            "status": status,
            "resolution_notes": "Provisioned and verified by IT Infrastructure Team." if status in ["Resolved", "Closed"] else None,
            "created_at": (datetime.now(timezone.utc) - timedelta(days=random.randint(1, 30))).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat()
        }
        ticket_manager.tickets.append(t)
        ticket_manager._next_id += 1

    return {
        "employees": len(employee_manager.employees),
        "leave_records": sum(len(d["history"]) for d in leave_manager.employee_leaves.values()),
        "meetings": sum(len(m) for m in meeting_manager.meetings.values()),
        "tickets": len(ticket_manager.tickets)
    }


if __name__ == "__main__":
    em = EmployeeManager()
    lm = LeaveManager()
    mm = MeetingManager()
    tm = TicketManager()
    pm = PolicyManager()

    stats = seed_services(em, lm, mm, tm, pm)
    print("Gyan Labs HRMS Seeding Completed:")
    for k, v in stats.items():
        print(f"  • {k.capitalize()}: {v}")
