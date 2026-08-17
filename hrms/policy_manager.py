"""
#Gyan Labs HRMS - HR Policy & Onboarding Knowledge Base Subsystem
=================================================================
Provides fast retrieval of company policies, North American PTO benchmarks,
probation guidelines, health benefits, RRSP/401(k) retirement matches, and
automated role-specific onboarding checklist roadmaps.
"""

from typing import Dict, List, Any, Optional
from datetime import date


class PolicyManager:
    def __init__(self):
        self.policies: Dict[str, Dict[str, Any]] = {
            "leave_policy": {
                "title": "#Gyan Labs North American PTO & Leave Policy",
                "category": "Time Off & Benefits",
                "summary": "20 Paid Vacation Days (PTO), 10 Sick & Mental Health Days, 5 Personal Days, plus 11-12 Statutory / Federal Holidays.",
                "details": (
                    "Vacation PTO accrues at 1.67 days per month worked. Up to 10 days of unused vacation can be "
                    "carried forward annually. Sick leave of more than 3 consecutive business days requires medical certification. "
                    "Unused accrued vacation is fully encashable upon formal offboarding in compliance with provincial and federal labor standards."
                )
            },
            "probation_policy": {
                "title": "Probation, Onboarding & Confirmation Policy",
                "category": "Employment Standards",
                "summary": "Standard 90-day (3-month) probationary period with milestone syncs at 30, 60, and 90 days.",
                "details": (
                    "During probation, employee progress is evaluated on AI systems engineering deliverable quality, code review participation, "
                    "and cross-functional team alignment. Notice period during probation is 2 weeks (10 business days); 4 weeks post-confirmation."
                )
            },
            "remote_work_policy": {
                "title": "Hybrid Workplace & Remote Collaboration Policy",
                "category": "Workplace Arrangements",
                "summary": "Hybrid-first model: Core collaboration focus on Tuesday & Thursday; flexible remote work otherwise.",
                "details": (
                    "#Gyan Labs provides a $1,000 USD / $1,350 CAD one-time home office setup reimbursement and "
                    "$100 USD / $135 CAD per month for high-speed fiber internet and mobile communication."
                )
            },
            "equipment_policy": {
                "title": "Developer Hardware, IT Assets & GPU Compute Policy",
                "category": "IT Infrastructure & Security",
                "summary": "Apple MacBook Pro 16\" (M3 Max, 64GB RAM) / Linux Workstations, dual 4K displays, and dedicated Cloud GPU cluster access.",
                "details": (
                    "Every new engineer is entitled to top-tier hardware, YubiKey 5C NFC dual security keys, and dedicated "
                    "NVIDIA H100 / A100 GPU cluster access hosted in Canadian and US-East data centers. Requisitions are processed via the HRMS IT ticketing tool."
                )
            },
            "learning_stipend": {
                "title": "Continuous Learning & Tier-1 AI Conference Sponsorship",
                "category": "Growth & Benefits",
                "summary": "$2,000 USD / $2,700 CAD annual professional development budget + 100% conference sponsorship.",
                "details": (
                    "Employees co-authoring or presenting papers at tier-1 AI conferences (NeurIPS, ICML, ICLR, CVPR, ACL, KDD, AAAI) "
                    "receive 100% full corporate sponsorship including registration, flights, and accommodations."
                )
            },
            "retirement_and_health": {
                "title": "Extended Health, Dental & Retirement Plans (RRSP / 401k)",
                "category": "Compensation & Benefits",
                "summary": "100% employer-paid extended health/dental + 5% Group RRSP match (Canada) / 4% 401(k) match (US).",
                "details": (
                    "Comprehensive prescription drug, vision, paramedical, dental, and 24/7 EFAP mental health coverage. "
                    "#Gyan Labs matches employee retirement contributions up to 5% base salary in Canada (Group RRSP) and 4% in the US (401k)."
                )
            }
        }

    def search_policy(self, query: str) -> str:
        """
        Search #Gyan Labs HR policies by keyword or topic.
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
            return f"No policies found matching query '{query}'. Available policy areas: {', '.join(self.policies.keys())}."
        return "\n---\n".join(matches)

    def generate_onboarding_checklist(self, employee_name: str, designation: str, department: str) -> str:
        """
        Generates a comprehensive Day-1 to Day-30 onboarding roadmap tailored for a new #Gyan Labs hire.
        """
        return f"""
# 🚀 #Gyan Labs Onboarding Roadmap for {employee_name} ({designation} - {department})

## Day 1: Welcome, Identity & Access Setup
- [ ] Welcome email dispatched with corporate Google Workspace credentials (`@gyanlabs.ai`)
- [ ] IT Workstation provisioned (MacBook Pro 16" M3 Max / Linux Workstation + dual YubiKeys)
- [ ] Added to #Gyan Labs Slack channels: `#general`, `#engineering`, `#ai-research`, `#announcements`
- [ ] 1:1 Intro meeting with Reporting Manager

## Week 1: Ramp-up & Context
- [ ] Complete #Gyan Labs Security Compliance (SOC 2, Zero-Trust, PIPEDA/GDPR privacy)
- [ ] Local dev environment & HashGyan Cloud GPU cluster sandbox access configured
- [ ] Architecture deep-dive walkthrough with Team Systems Lead
- [ ] Team welcome lunch / virtual coffee connect

## Month 1: Milestone & 30-Day Check-in
- [ ] First code contribution / pull request merged or research experiment benchmarked
- [ ] 30-Day feedback review with Reporting Manager
- [ ] Finalize quarterly OKRs (Objectives & Key Results)
"""
