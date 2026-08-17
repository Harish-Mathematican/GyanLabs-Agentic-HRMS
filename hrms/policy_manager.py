"""
Gyan Labs HRMS - HR Policy & Onboarding Knowledge Base Subsystem
================================================================
Provides fast retrieval of company policies, probation guidelines,
benefits, working hours, and automated onboarding checklist generators.
"""

from typing import Dict, List, Any, Optional
from datetime import date


class PolicyManager:
    def __init__(self):
        self.policies: Dict[str, Dict[str, Any]] = {
            "leave_policy": {
                "title": "Gyan Labs Paid Time Off & Leave Policy",
                "category": "Time Off",
                "summary": "12 Casual Leaves, 10 Sick Leaves, 15 Earned Leaves per calendar year.",
                "details": (
                    "Employees accrue 1.25 Earned Leave days per month. Unused Earned Leaves "
                    "up to 30 days can be carried forward annually. Sick leave of more than 3 consecutive "
                    "days requires a registered medical certificate."
                )
            },
            "probation_policy": {
                "title": "Probation and Confirmation Policy",
                "category": "Employment Terms",
                "summary": "Standard 3-month probation period with milestone reviews at 30, 60, and 90 days.",
                "details": (
                    "During probation, employee progress is evaluated on core AI research, software engineering "
                    "deliverables, and team collaboration. Notice period during probation is 15 days."
                )
            },
            "remote_work_policy": {
                "title": "Hybrid & Remote Work Policy",
                "category": "Workplace",
                "summary": "Flexible hybrid model: Core collaboration days Tuesday & Thursday.",
                "details": (
                    "Engineers and researchers may work remotely with manager approval. Gyan Labs provides a "
                    "$750 one-time home office setup stipend and $75/month high-speed internet reimbursement."
                )
            },
            "equipment_policy": {
                "title": "Hardware & Cloud Compute Allocation Policy",
                "category": "IT & Infrastructure",
                "summary": "Apple MacBook Pro M3 Max / Linux GPU Workstations & Cloud Compute Credits.",
                "details": (
                    "Every new engineer is entitled to a top-tier laptop, secondary 4K display, and dedicated "
                    "Gyan Labs GPU cluster / Cloud sandbox access. Assets must be logged via IT Requisition."
                )
            },
            "learning_stipend": {
                "title": "Continuous Learning & Research Conference Grant",
                "category": "Benefits & Growth",
                "summary": "$1,500 annual learning budget for AI research papers, courses, and conference travel.",
                "details": (
                    "Employees presenting papers at major AI conferences (NeurIPS, ICML, CVPR, ACL) receive full "
                    "travel and accommodation sponsorship from Gyan Labs."
                )
            }
        }

    def search_policy(self, query: str) -> str:
        """
        Search Gyan Labs HR policies by keyword.
        """
        q = query.lower()
        matches = []
        for key, p in self.policies.items():
            if q in key or q in p["title"].lower() or q in p["summary"].lower() or q in p["details"].lower():
                matches.append(
                    f"### {p['title']} [{p['category']}]\n"
                    f"**Summary:** {p['summary']}\n"
                    f"**Details:** {p['details']}\n"
                )
        if not matches:
            return f"No policies found matching query '{query}'. Available topics: {', '.join(self.policies.keys())}."
        return "\n---\n".join(matches)

    def generate_onboarding_checklist(self, employee_name: str, designation: str, department: str) -> str:
        """
        Generates a comprehensive Day-1 to Day-30 onboarding checklist for a new Gyan Labs hire.
        """
        return f"""
# 🚀 Gyan Labs Onboarding Roadmap for {employee_name} ({designation} - {department})

## Day 1: Welcome & Setup
- [ ] Welcome email dispatched with corporate Google Workspace credentials (`@gyanlabs.ai`)
- [ ] IT Workstation provisioned (MacBook Pro / GPU Workstation)
- [ ] Added to Gyan Labs Slack channels: `#general`, `#engineering`, `#ai-research`, `#announcements`
- [ ] 1:1 Intro meeting with Reporting Manager

## Week 1: Ramp-up & Context
- [ ] Complete Gyan Labs Code of Conduct & Information Security compliance
- [ ] Local dev environment & Cloud GPU cluster access configured
- [ ] Architecture deep-dive walkthrough with Team Tech Lead
- [ ] Team welcome lunch / virtual coffee connect

## Month 1: Milestone & 30-Day Check-in
- [ ] First code contribution / PR merged or research notebook published
- [ ] 30-Day feedback review with Manager
- [ ] Set OKRs (Objectives & Key Results) for the upcoming quarter
"""
