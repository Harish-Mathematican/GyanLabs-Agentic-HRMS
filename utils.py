"""
Gyan Labs HRMS - Seed Services & Data Generator (Canadian Tech Hub Roster)
==========================================================================
Populates employee directories, manager hierarchies, multi-category leave balances,
scheduled calendar syncs, and IT requisition tickets for Gyan Labs / HashGyan Canada.

DISCLAIMER:
All names, personas, job titles, and contact information are 100% fictional and
synthetically generated solely for educational and open-source demonstration purposes.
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
    Seeds all HRMS managers with coherent #Gyan Labs enterprise data
    featuring an authentic, diverse Canadian workforce across Toronto, Vancouver & Montreal hubs.
    """

    employees_data = [
        # --- Executive Leadership & Founders ---
        {
            "emp_id": "E001",
            "name": "Harish Dhakal",
            "manager_id": None,
            "email": "harish.dhakal@gyanlabs.ai",
            "department": "Executive",
            "designation": "Chief Technology Officer & Co-Founder"
        },
        {
            "emp_id": "E002",
            "name": "Émilie Bouchard",
            "manager_id": None,
            "email": "emilie.bouchard@gyanlabs.ai",
            "department": "Executive",
            "designation": "Head of AI Research & Operations (Montreal Hub)"
        },

        # --- AI Research & LLM Systems (under Harish Dhakal) ---
        {
            "emp_id": "E003",
            "name": "Liam Tremblay",
            "manager_id": "E001",
            "email": "liam.tremblay@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Principal AI Systems Architect"
        },
        {
            "emp_id": "E004",
            "name": "Maya Campbell",
            "manager_id": "E003",
            "email": "maya.campbell@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Senior Generative AI & Agentic Systems Engineer"
        },
        {
            "emp_id": "E005",
            "name": "Olivier Roy",
            "manager_id": "E003",
            "email": "olivier.roy@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Machine Learning Research Scientist"
        },
        {
            "emp_id": "E006",
            "name": "Chloe Gagnon",
            "manager_id": "E003",
            "email": "chloe.gagnon@gyanlabs.ai",
            "department": "AI Research",
            "designation": "LLM Alignment & Evaluation Engineer"
        },

        # --- Platform Engineering & Cloud Infrastructure (under Émilie) ---
        {
            "emp_id": "E007",
            "name": "Lucas MacDonald",
            "manager_id": "E002",
            "email": "lucas.macdonald@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Staff Cloud & MLOps Infrastructure Lead"
        },
        {
            "emp_id": "E008",
            "name": "Sophie Lefebvre",
            "manager_id": "E007",
            "email": "sophie.lefebvre@gyanlabs.ai",
            "department": "Product",
            "designation": "Senior Product Manager - Agentic Platforms"
        },
        {
            "emp_id": "E009",
            "name": "Benjamin Côté",
            "manager_id": "E007",
            "email": "benjamin.cote@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Senior Distributed Systems Engineer"
        },
        {
            "emp_id": "E010",
            "name": "Isabella Morin",
            "manager_id": "E007",
            "email": "isabella.morin@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Fullstack Developer & MCP Integrations Engineer"
        },

        # --- Data Platform & Applied AI Solutions ---
        {
            "emp_id": "E011",
            "name": "Marcus Leblanc",
            "manager_id": "E002",
            "email": "marcus.leblanc@gyanlabs.ai",
            "department": "Data Engineering",
            "designation": "Lead Data Platform Architect"
        },
        {
            "emp_id": "E012",
            "name": "Connor O'Connor",
            "manager_id": "E011",
            "email": "connor.oconnor@gyanlabs.ai",
            "department": "Data Engineering",
            "designation": "Senior Data Pipeline & Vector DB Engineer"
        },

        # --- Information Security & People Operations ---
        {
            "emp_id": "E013",
            "name": "Charlotte Bélanger",
            "manager_id": "E001",
            "email": "charlotte.belanger@gyanlabs.ai",
            "department": "Security & IT",
            "designation": "Chief Information Security & Zero-Trust Lead"
        },
        {
            "emp_id": "E014",
            "name": "Jackson Fraser",
            "manager_id": "E002",
            "email": "jackson.fraser@gyanlabs.ai",
            "department": "People Ops",
            "designation": "Senior People Operations & Talent Partner"
        },
        {
            "emp_id": "E015",
            "name": "Audrey Simard",
            "manager_id": "E014",
            "email": "audrey.simard@gyanlabs.ai",
            "department": "People Ops",
            "designation": "Technical HR & Onboarding Specialist"
        }
    ]

    # 1. Populate Employee Manager
    for emp in employees_data:
        emp_id = emp["emp_id"]
        employee_manager.employees[emp_id] = emp
        employee_manager.manager_map[emp_id] = emp["manager_id"]

    # 2. Populate Leave Manager with realistic history and Canadian PTO allowances
    current_date = date.today()
    request_id_counter = 101

    for emp in employees_data:
        emp_id = emp["emp_id"]
        # Custom realistic North American PTO balances
        leave_manager.employee_leaves[emp_id]["casual"] = random.randint(3, 5)   # Personal / Flex
        leave_manager.employee_leaves[emp_id]["sick"] = random.randint(7, 10)    # Sick & Mental Health
        leave_manager.employee_leaves[emp_id]["earned"] = random.randint(15, 20) # Vacation / PTO

        # Seed 2-4 past leave history events
        num_leaves = random.randint(2, 4)
        for _ in range(num_leaves):
            days_ago = random.randint(10, 120)
            leave_date = current_date - timedelta(days=days_ago)
            category = random.choice(["Vacation PTO", "Sick Leave", "Personal Day"])
            reasons = {
                "Vacation PTO": "Family trip to Banff / Whistler / West Coast",
                "Sick Leave": "Recovery from seasonal flu",
                "Personal Day": "Personal errands and home appointments"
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
        "Quarterly Canadian Tech Hub Roadmap Planning",
        "1:1 Bi-weekly Mentorship & Progress Sync",
        "Production Incident Post-Mortem & Safeguards",
        "Model Context Protocol (MCP) Design Discussion",
        "Zero-Trust Cloud Security & Compliance Audit"
    ]
    locations = [
        "Google Meet - Montreal Hub Room",
        "Toronto Innovation Hub (Boardroom 5A)",
        "Vancouver Pacific Lounge / Virtual",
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
        ("Apple MacBook Pro 16\" M3 Max (64GB RAM)", "Primary Developer Machine for Agentic AI Workflows", "High"),
        ("Dell UltraSharp 32\" 4K USB-C Hub Monitor", "Dual-Monitor Home Office Setup", "Medium"),
        ("Cloud GPU Instance Cluster Access (8x H100)", "Distributed Model Training & Benchmark Evaluation", "Critical"),
        ("Logitech MX Master 3S + Mechanical Keyboard", "Ergonomic Peripherals Requisition", "Low"),
        ("YubiKey 5C NFC Enterprise Security Key", "Two-Factor Zero-Trust Access Token", "High"),
        ("JetBrains All Products / Cursor AI Enterprise License", "Core IDE & Agentic Developer Suite", "Medium")
    ]

    num_tickets = random.randint(15, 25)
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
            "resolution_notes": "Provisioned and verified by IT Security & Infrastructure Team." if status in ["Resolved", "Closed"] else None,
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
    print("Gyan Labs Canada HRMS Seeding Completed:")
    for k, v in stats.items():
        print(f"  • {k.capitalize()}: {v}")
