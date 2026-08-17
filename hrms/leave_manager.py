"""
Gyan Labs HRMS - Leave & Paid Time Off (PTO) Subsystem
======================================================
Manages multi-category leave balances (Casual, Sick, Earned/PTO),
leave applications, date validation, and historical audit logs.
"""

from collections import defaultdict
from typing import Dict, List, Any
from datetime import date
from hrms.schemas import LeaveApplyRequest, LeaveBalance, LeaveHistoryItem


class LeaveManager:
    def __init__(self):
        # emp_id -> {"casual": 12, "sick": 10, "earned": 15, "history": []}
        self.employee_leaves: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {
                "casual": 12,
                "sick": 10,
                "earned": 15,
                "history": []
            }
        )
        self._request_counter: int = 1001

    def get_leave_balance(self, employee_id: str) -> str:
        """
        Get detailed leave balance for an employee across all categories.
        """
        if employee_id not in self.employee_leaves:
            # Default auto-provision for initialized employee
            data = self.employee_leaves[employee_id]
        else:
            data = self.employee_leaves[employee_id]

        c = data.get("casual", 0)
        s = data.get("sick", 0)
        e = data.get("earned", 0)
        total = c + s + e
        return (
            f"Leave Balance for {employee_id}:\n"
            f"  • Casual Leave (CL): {c} days\n"
            f"  • Sick Leave (SL): {s} days\n"
            f"  • Earned Leave / PTO (EL): {e} days\n"
            f"  • Total Available: {total} days remaining."
        )

    def apply_leave(self, req: LeaveApplyRequest) -> str:
        """
        Apply for leave with category deduction and validation.
        """
        emp_id = req.emp_id
        leave_type = req.leave_type.lower()
        requested_dates = req.leave_dates
        count = len(requested_dates)

        if count == 0:
            return "No leave dates specified in request."

        data = self.employee_leaves[emp_id]

        cat_map = {
            "casual": "casual",
            "sick": "sick",
            "earned": "earned",
            "floating holiday": "casual"
        }
        target_bucket = cat_map.get(leave_type, "casual")
        available = data.get(target_bucket, 0)

        if available < count:
            return (
                f"Insufficient {req.leave_type} balance for {emp_id}: "
                f"Requested {count} day(s), but only {available} available."
            )

        # Deduct balance
        data[target_bucket] -= count
        req_id = self._request_counter
        self._request_counter += 1

        # Record history entries
        for d in requested_dates:
            entry = {
                "history_id": len(data["history"]) + 1,
                "emp_id": emp_id,
                "leave_type": req.leave_type,
                "leave_date": d if isinstance(d, date) else date.fromisoformat(str(d)),
                "reason": req.reason,
                "request_id": req_id
            }
            data["history"].append(entry)

        remaining_total = data["casual"] + data["sick"] + data["earned"]
        date_str_list = [str(d) for d in requested_dates]

        return (
            f"Leave approved for {emp_id} for {count} day(s) ({', '.join(date_str_list)}).\n"
            f"Type: {req.leave_type} | Remaining {req.leave_type} Balance: {data[target_bucket]} days "
            f"(Total PTO Balance: {remaining_total} days)."
        )

    def get_leave_history(self, employee_id: str) -> str:
        """
        Retrieve formatted history of leaves taken by the employee.
        """
        if employee_id not in self.employee_leaves or not self.employee_leaves[employee_id]["history"]:
            return f"No leave history records found for employee {employee_id}."

        history = self.employee_leaves[employee_id]["history"]
        lines = [f"Leave History for {employee_id} ({len(history)} records):"]
        for record in history:
            ld = record["leave_date"]
            d_str = ld.strftime("%b %d, %Y") if hasattr(ld, "strftime") else str(ld)
            l_type = record.get("leave_type", "Leave")
            reason = record.get("reason", "N/A")
            lines.append(f"  - {d_str} | Category: {l_type} | Reason: {reason}")

        return "\n".join(lines)
