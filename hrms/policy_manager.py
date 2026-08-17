"""
#Gyan Labs HRMS - HR Policy & Onboarding Knowledge Base Subsystem
=================================================================
Provides region-aware policy lookup (Canada vs. United States) covering
PTO rules, Group RRSP vs 401(k), health plans, WFH stipends, and
customized regional onboarding checklists.
"""

from typing import Dict, List, Any, Optional
from datetime import date


class PolicyManager:
    def __init__(self):
        self.regional_policies: Dict[str, Dict[str, Any]] = {
            # --- Canada Specific Policies ---
            "canada_leave_policy": {
                "country": "Canada",
                "title": "#Gyan Labs Canada PTO & Statutory Leave Policy",
                "category": "Time Off & Leaves",
                "summary": "20 Paid Vacation Days (PTO), 10 Sick & Mental Health Days, 5 Personal Days, plus 11 Canadian Statutory Holidays.",
                "details": (
                    "• Vacation PTO accrues at 1.67 days/month with up to 10 days annual carryover.\n"
                    "• 11 Statutory Holidays observed per province (e.g. Ontario Family Day, Quebec St-Jean-Baptiste Day).\n"
                    "• Full payout of accrued, unused vacation upon separation under Provincial Employment Standards (ESA/CNESST).\n"
                    "• Sick leave > 3 consecutive days requires a medical practitioner's note."
                )
            },
            "canada_benefits_retirement": {
                "country": "Canada",
                "title": "Canada Extended Health, Dental & Group RRSP Matching",
                "category": "Compensation & Benefits",
                "summary": "100% employer-paid extended medical/dental + 5% Group RRSP matching on base salary.",
                "details": (
                    "• 100% employer-paid coverage for prescription drugs, dental care, optical/vision, and paramedical practitioners (massage, physio, chiro).\n"
                    "• Group RRSP Matching: #Gyan Labs matches employee contributions dollar-for-dollar up to 5% of base salary.\n"
                    "• Mental Health: 24/7 confidential EFAP support with licensed Canadian therapists."
                )
            },
            "canada_remote_work": {
                "country": "Canada",
                "title": "Canada Hybrid Workspace & Connectivity Stipends",
                "category": "Workplace Arrangements",
                "summary": "$1,350 CAD one-time home office setup reimbursement + $135 CAD / month fiber internet stipend.",
                "details": (
                    "• $1,350 CAD one-time tax-free equipment allowance for ergonomic desk, chair, and lighting.\n"
                    "• $135 CAD monthly reimbursement for high-speed residential fiber internet and cell communication.\n"
                    "• Anchor in-office collaborative days: Tuesday & Thursday at Toronto, Montreal, and Vancouver hubs."
                )
            },
            "canada_learning_stipend": {
                "country": "Canada",
                "title": "Canada Continuous Learning & AI Conference Grants",
                "category": "Growth & Mastery",
                "summary": "$2,700 CAD annual professional development budget + 100% AI research conference travel sponsorship.",
                "details": (
                    "• $2,700 CAD per calendar year for courses, certifications, and technical books.\n"
                    "• 100% sponsorship (registration, flights, hotels) for presenting papers at NeurIPS, ICML, ICLR, CVPR, ACL."
                )
            },

            # --- United States Specific Policies ---
            "us_leave_policy": {
                "country": "United States",
                "title": "#Gyan Labs US PTO & Federal Holiday Policy",
                "category": "Time Off & Leaves",
                "summary": "20 Paid Vacation Days (PTO), 10 Sick & Wellness Days, 5 Flex Days, plus 12 US Federal Holidays.",
                "details": (
                    "• PTO accrues at 1.67 days/month with up to 10 days annual rollover.\n"
                    "• 12 US Federal Holidays observed (including Juneteenth, MLK Day, Thanksgiving & Black Friday).\n"
                    "• Accrued PTO payout upon termination in compliance with California (CA Labor Code § 227.3), Washington, and state regulations.\n"
                    "• Sick leave administered in accordance with applicable state and municipal paid sick leave ordinances."
                )
            },
            "us_benefits_retirement": {
                "country": "United States",
                "title": "US Healthcare (PPO/HDHP), HSA/FSA & 401(k) Matching",
                "category": "Compensation & Benefits",
                "summary": "Comprehensive PPO/HDHP Health/Dental/Vision + 4% 401(k) matching on eligible compensation.",
                "details": (
                    "• Choice of comprehensive nationwide PPO or HDHP (with annual HSA employer contribution of $1,000).\n"
                    "• 100% company-paid Dental and Vision insurance.\n"
                    "• 401(k) Retirement Plan: #Gyan Labs matches 100% of employee contributions up to 4% of eligible salary with immediate vesting.\n"
                    "• Mental Health: Free subscription to digital therapy and mindfulness counseling."
                )
            },
            "us_remote_work": {
                "country": "United States",
                "title": "US Hybrid Workspace & Connectivity Stipends",
                "category": "Workplace Arrangements",
                "summary": "$1,000 USD one-time home office setup reimbursement + $100 USD / month internet stipend.",
                "details": (
                    "• $1,000 USD one-time equipment reimbursement for home ergonomics.\n"
                    "• $100 USD monthly stipend for high-speed residential broadband and mobile services.\n"
                    "• Anchor collaborative days: Tuesday & Thursday at Seattle and Bay Area innovation centers."
                )
            },
            "us_learning_stipend": {
                "country": "United States",
                "title": "US Continuous Learning & AI Conference Grants",
                "category": "Growth & Mastery",
                "summary": "$2,000 USD annual learning budget + 100% AI research conference travel sponsorship.",
                "details": (
                    "• $2,000 USD per calendar year for technical development, research papers, and cloud certifications.\n"
                    "• 100% corporate sponsorship for authors/presenters at tier-1 AI conferences (NeurIPS, ICML, ICLR, CVPR, ACL)."
                )
            }
        }

    def search_policy(self, query: str, country: Optional[str] = None) -> str:
        """
        Search #Gyan Labs HR policies by topic and optionally filter by country ('Canada' or 'United States').
        """
        q = query.lower()
        target_country = None
        if country:
            target_country = "Canada" if "can" in country.lower() else "United States"

        matches = []
        for key, p in self.regional_policies.items():
            # Country filter
            if target_country and p["country"] != target_country:
                continue

            if (
                q in key
                or q in p["title"].lower()
                or q in p["category"].lower()
                or q in p["summary"].lower()
                or q in p["details"].lower()
            ):
                flag = "🇨🇦" if p["country"] == "Canada" else "🇺🇸"
                matches.append(
                    f"### {flag} {p['title']} [{p['category']} - {p['country']}]\n"
                    f"**Summary:** {p['summary']}\n"
                    f"**Details:**\n{p['details']}\n"
                )

        if not matches:
            region_str = f" for {target_country}" if target_country else ""
            return f"No policies found matching query '{query}'{region_str}. Try searching for 'leave', 'retirement', 'remote', or 'learning'."

        return "\n---\n".join(matches)

    def generate_onboarding_checklist(
        self,
        employee_name: str,
        designation: str,
        department: str,
        country: str = "Canada",
        hub_location: str = "Toronto, ON"
    ) -> str:
        """
        Generates a region-specific Day-1 to Day-30 onboarding roadmap for Canada or United States.
        """
        is_canada = "can" in country.lower()
        country_name = "Canada" if is_canada else "United States"
        flag = "🇨🇦" if is_canada else "🇺🇸"
        retirement_plan = "Group RRSP enrollment (5% match)" if is_canada else "401(k) Retirement enrollment (4% match)"
        currency = "CAD" if is_canada else "USD"
        stipend = "$1,350 CAD" if is_canada else "$1,000 USD"
        tax_form = "TD1 & Provincial Tax Forms" if is_canada else "W-4 & State Withholding Forms"

        return f"""
# 🚀 #Gyan Labs Onboarding Roadmap {flag} ({country_name})
**Employee:** {employee_name} | **Role:** {designation} ({department}) | **Hub:** {hub_location}

## Day 1: Identity, Hardware & Zero-Trust Setup
- [ ] Welcome email dispatched with corporate Google Workspace credentials (`@gyanlabs.ai`)
- [ ] Provision MacBook Pro 16" M3 Max / Linux Workstation + Dual YubiKeys (shipped from nearest regional depot)
- [ ] Added to #Gyan Labs Slack channels: `#general`, `#engineering`, `#ai-research`, `#{hub_location.split(',')[0].lower()}-hub`
- [ ] 1:1 Intro meeting with Reporting Manager

## Week 1: Regional HR, Tax & Security Compliance
- [ ] Complete {tax_form} in the #Gyan Labs People Portal
- [ ] Enroll in {retirement_plan}
- [ ] Claim home office setup reimbursement ({stipend})
- [ ] Complete Zero-Trust Security Compliance & SOC 2 certification
- [ ] Local dev environment & HashGyan Cloud GPU cluster sandbox access configured

## Month 1: Milestone & 30-Day Check-in
- [ ] First code contribution / pull request merged or research experiment benchmarked
- [ ] 30-Day feedback review with Reporting Manager
- [ ] Finalize quarterly OKRs (Objectives & Key Results)
"""
