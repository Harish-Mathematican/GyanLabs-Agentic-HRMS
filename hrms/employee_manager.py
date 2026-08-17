"""
#Gyan Labs HRMS - Employee Directory & Org Hierarchy Manager
============================================================
Handles employee creation, lookup, fuzzy name search, manager chain,
department tracking, regional filtering (Canada / United States), and direct report queries.
"""

from typing import List, Dict, Optional, Any
from difflib import get_close_matches
from hrms.schemas import EmployeeCreate, EmployeeRead


class EmployeeManager:
    def __init__(self):
        # emp_id -> employee dict
        self.employees: Dict[str, Dict[str, Any]] = {}
        # emp_id -> manager_id
        self.manager_map: Dict[str, Optional[str]] = {}

    def get_next_emp_id(self) -> str:
        """
        Generate the next sequential #Gyan Labs employee ID (e.g. E001, E002, ...).
        """
        if not self.employees:
            return "E001"
        valid_ids = []
        for eid in self.employees.keys():
            if eid.startswith("E") and eid[1:].isdigit():
                valid_ids.append(int(eid[1:]))
        if not valid_ids:
            return f"E{len(self.employees) + 1:03d}"
        max_id = max(valid_ids)
        return f"E{max_id + 1:03d}"

    def add_employee(self, emp: EmployeeCreate) -> Dict[str, Any]:
        """
        Add a new employee to #Gyan Labs directory with regional hub assignment.
        Raises ValueError if emp_id exists or manager_id is invalid.
        """
        emp_id = emp.emp_id
        if emp_id in self.employees:
            raise ValueError(f"Employee with ID '{emp_id}' already exists.")

        if emp.manager_id and emp.manager_id not in self.employees:
            raise ValueError(f"Manager ID '{emp.manager_id}' does not exist in #Gyan Labs directory.")

        emp_dict = emp.model_dump()
        self.employees[emp_id] = emp_dict
        self.manager_map[emp_id] = emp.manager_id
        return emp_dict

    def get_employee_details(self, emp_id: str) -> Dict[str, Any]:
        """
        Retrieve complete profile for an employee ID, including regional hub and manager.
        """
        if emp_id not in self.employees:
            raise ValueError(f"Employee ID '{emp_id}' not found.")
        emp = dict(self.employees[emp_id])
        mgr_id = self.manager_map.get(emp_id)
        if mgr_id and mgr_id in self.employees:
            emp["manager_name"] = self.employees[mgr_id]["name"]
            emp["manager_email"] = self.employees[mgr_id]["email"]
        else:
            emp["manager_name"] = "None (Executive / Founder)"
            emp["manager_email"] = None
        return emp

    def search_employee_by_name(self, name_query: str, n: int = 5, cutoff: float = 0.5) -> List[str]:
        """
        Fuzzy search for employee IDs by name.
        """
        all_names = [e["name"] for e in self.employees.values()]
        # Direct substring match first
        exact_matches = [
            eid for eid, data in self.employees.items()
            if name_query.lower() in data["name"].lower()
        ]
        if exact_matches:
            return exact_matches

        # Fallback to fuzzy match
        matches = get_close_matches(name_query, all_names, n=n, cutoff=cutoff)
        return [eid for eid, data in self.employees.items() if data["name"] in matches]

    def get_manager(self, emp_id: str) -> str:
        """
        Return manager's ID, Name, and Email.
        """
        if emp_id not in self.employees:
            raise ValueError(f"Employee ID '{emp_id}' not found.")
        mgr_id = self.manager_map.get(emp_id)
        if not mgr_id or mgr_id not in self.employees:
            return "No manager assigned (Executive / Top Level)."
        mgr = self.employees[mgr_id]
        return f"{mgr_id} - {mgr['name']} ({mgr.get('designation', 'Manager')}, {mgr['email']})"

    def get_direct_reports(self, manager_id: str) -> List[Dict[str, str]]:
        """
        Get all direct reports under a specific manager.
        """
        if manager_id not in self.employees:
            raise ValueError(f"Manager ID '{manager_id}' not found.")
        reports = [
            {
                "emp_id": eid,
                "name": self.employees[eid]["name"],
                "designation": self.employees[eid].get("designation", "Team Member"),
                "email": self.employees[eid]["email"],
                "country": self.employees[eid].get("country", "Canada"),
                "hub_location": self.employees[eid].get("hub_location", "Toronto, ON")
            }
            for eid, mgr in self.manager_map.items()
            if mgr == manager_id
        ]
        return reports

    def get_all_employees(
        self,
        department: Optional[str] = None,
        country: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        List all employees, optionally filtered by department and country (Canada or United States).
        """
        emps = list(self.employees.values())
        if department:
            emps = [e for e in emps if e.get("department", "").lower() == department.lower()]
        if country:
            country_norm = "Canada" if "can" in country.lower() else "United States"
            emps = [e for e in emps if e.get("country", "").lower() == country_norm.lower()]
        return emps
