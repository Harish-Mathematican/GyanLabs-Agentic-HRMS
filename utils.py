"""
#Gyan Labs HRMS - Seed Services & Data Generator (North American Roster: Canada & US)
======================================================================================
Populates employee directories, manager hierarchies, multi-category leave balances,
scheduled calendar syncs, and IT requisition tickets across Canadian & US tech hubs.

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
    featuring a cross-border North American workforce (Canada 🇨🇦 & United States 🇺🇸).
    """

    employees_data = [
        # ==========================================
        # 1. EXECUTIVE LEADERSHIP & FOUNDERS
        # ==========================================
        {
            "emp_id": "E001",
            "name": "Harish Dhakal",
            "manager_id": None,
            "email": "harish.dhakal@gyanlabs.ai",
            "department": "Executive",
            "designation": "Chief Technology Officer & Co-Founder",
            "country": "Canada",
            "hub_location": "Toronto, ON"
        },
        {
            "emp_id": "E002",
            "name": "Émilie Bouchard",
            "manager_id": None,
            "email": "emilie.bouchard@gyanlabs.ai",
            "department": "Executive",
            "designation": "Head of AI Research & Operations",
            "country": "Canada",
            "hub_location": "Montreal, QC"
        },

        # ==========================================
        # 2. AI RESEARCH & AGENTIC SYSTEMS (Canada Hubs)
        # ==========================================
        {
            "emp_id": "E003",
            "name": "Liam Tremblay",
            "manager_id": "E001",
            "email": "liam.tremblay@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Principal AI Systems Architect",
            "country": "Canada",
            "hub_location": "Toronto, ON"
        },
        {
            "emp_id": "E004",
            "name": "Maya Campbell",
            "manager_id": "E003",
            "email": "maya.campbell@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Senior Generative AI & Agentic Systems Engineer",
            "country": "Canada",
            "hub_location": "Vancouver, BC"
        },
        {
            "emp_id": "E005",
            "name": "Olivier Roy",
            "manager_id": "E003",
            "email": "olivier.roy@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Machine Learning Research Scientist",
            "country": "Canada",
            "hub_location": "Montreal, QC"
        },
        {
            "emp_id": "E006",
            "name": "Chloe Gagnon",
            "manager_id": "E003",
            "email": "chloe.gagnon@gyanlabs.ai",
            "department": "AI Research",
            "designation": "LLM Alignment & Evaluation Engineer",
            "country": "Canada",
            "hub_location": "Montreal, QC"
        },

        # ==========================================
        # 3. PLATFORM & CLOUD INFRASTRUCTURE (Canada Hubs)
        # ==========================================
        {
            "emp_id": "E007",
            "name": "Lucas MacDonald",
            "manager_id": "E002",
            "email": "lucas.macdonald@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Staff Cloud & MLOps Infrastructure Lead",
            "country": "Canada",
            "hub_location": "Toronto, ON"
        },
        {
            "emp_id": "E008",
            "name": "Sophie Lefebvre",
            "manager_id": "E007",
            "email": "sophie.lefebvre@gyanlabs.ai",
            "department": "Product",
            "designation": "Senior Product Manager - Agentic Platforms",
            "country": "Canada",
            "hub_location": "Montreal, QC"
        },
        {
            "emp_id": "E009",
            "name": "Benjamin Côté",
            "manager_id": "E007",
            "email": "benjamin.cote@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Senior Distributed Systems Engineer",
            "country": "Canada",
            "hub_location": "Quebec City, QC"
        },
        {
            "emp_id": "E010",
            "name": "Isabella Morin",
            "manager_id": "E007",
            "email": "isabella.morin@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Fullstack Developer & MCP Integrations Engineer",
            "country": "Canada",
            "hub_location": "Ottawa, ON"
        },

        # ==========================================
        # 4. UNITED STATES INNOVATION HUBS (SF, Seattle, NY, Austin)
        # ==========================================
        {
            "emp_id": "E011",
            "name": "Ethan Sullivan",
            "manager_id": "E001",
            "email": "ethan.sullivan@gyanlabs.ai",
            "department": "Engineering",
            "designation": "VP of US Engineering & Platforms",
            "country": "United States",
            "hub_location": "San Francisco, CA"
        },
        {
            "emp_id": "E012",
            "name": "Ava Henderson",
            "manager_id": "E011",
            "email": "ava.henderson@gyanlabs.ai",
            "department": "AI Research",
            "designation": "Staff Applied LLM Scientist",
            "country": "United States",
            "hub_location": "Seattle, WA"
        },
        {
            "emp_id": "E013",
            "name": "Noah Reynolds",
            "manager_id": "E011",
            "email": "noah.reynolds@gyanlabs.ai",
            "department": "Data Engineering",
            "designation": "Lead Vector Database & Data Pipeline Architect",
            "country": "United States",
            "hub_location": "New York, NY"
        },
        {
            "emp_id": "E014",
            "name": "Harper Martinez",
            "manager_id": "E011",
            "email": "harper.martinez@gyanlabs.ai",
            "department": "Engineering",
            "designation": "Senior GPU Acceleration Engineer",
            "country": "United States",
            "hub_location": "Austin, TX"
        },

        # ==========================================
        # 5. SECURITY & PEOPLE OPERATIONS (Cross-Border)
        # ==========================================
        {
            "emp_id": "E015",
            "name": "Charlotte Bélanger",
            "manager_id": "E001",
            "email": "charlotte.belanger@gyanlabs.ai",
            "department": "Security & IT",
            "designation": "Chief Information Security & Zero-Trust Lead",
            "country": "Canada",
            "hub_location": "Montreal, QC"
        },
        {
            "emp_id": "E016",
            "name": "Jackson Fraser",
            "manager_id": "E002",
            "email": "jackson.fraser@gyanlabs.ai",
            "department": "People Ops",
            "designation": "Senior People Operations & Talent Partner (North America)",
            "country": "Canada",
            "hub_location": "Toronto, ON"
        }
    ]

    # 1. Populate Employee Manager
    for emp in employees_data:
        emp_id = emp["emp_id"]
        employee_manager.employees[emp_id] = emp
        employee_manager.manager_map[emp_id] = emp["manager_id"]

    # 2. Populate Leave Manager with realistic North American PTO pools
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
                "Vacation PTO": "Family vacation (Banff / Whistler / Tahoe)",
                "Sick Leave": "Recovery from seasonal flu",
                "Personal Day": "Personal appointments & family time"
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
        "Cross-Border US/Canada AI Strategy Sync",
        "1:1 Bi-weekly Mentorship & Progress Sync",
        "Production Incident Post-Mortem & Safeguards",
        "Model Context Protocol (MCP) Design Discussion",
        "Zero-Trust Security & SOC 2 Compliance Audit"
    ]
    locations = [
        "Google Meet - Montreal/Toronto AI Room",
        "San Francisco Innovation Hub (Floor 12)",
        "Seattle Pacific Boardroom / Virtual",
        "HashGyan Command Center"
    ]

    for emp in employees_data:
        emp_id = emp["emp_id"]
        num_meetings = random.randint(2, 4)
        for i in range(num_meetings):
            meeting_day = current_date + timedelta(days=random.randint(1, 14))
            hour = random.choice([10, 11, 14, 15, 16])
            dt = datetime(meeting_day.year, meeting_day.month, meeting_day.day, hour, 0, 0)
            dt_iso = dt.isoformat()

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
    print("#Gyan Labs North American HRMS Seeding Completed:")
    for k, v in stats.items():
        print(f"  • {k.capitalize()}: {v}")
