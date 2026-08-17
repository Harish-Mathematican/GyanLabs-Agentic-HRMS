"""
Gyan Labs HRMS - IT Asset & Requisition Ticket Manager
======================================================
Manages hardware provisioning, software licenses, developer workstations,
SLA priorities (Low, Medium, High, Critical), and ticket lifecycle.
"""

from typing import List, Dict, Optional, Any
from datetime import datetime, timezone
from hrms.schemas import TicketCreate, TicketStatusUpdate, TicketRead


class TicketManager:
    def __init__(self):
        self.tickets: List[Dict[str, Any]] = []
        self._next_id: int = 101

    def create_ticket(self, req: TicketCreate) -> str:
        """
        Create a new IT equipment / software license ticket.
        """
        ticket_id = f"GL-T{self._next_id:04d}"
        now_iso = datetime.now(timezone.utc).isoformat()

        ticket = {
            "ticket_id": ticket_id,
            "emp_id": req.emp_id,
            "item": req.item,
            "reason": req.reason,
            "priority": req.priority,
            "status": "Open",
            "resolution_notes": None,
            "created_at": now_iso,
            "updated_at": now_iso
        }
        self.tickets.append(ticket)
        self._next_id += 1
        return (
            f"Ticket [{ticket_id}] raised successfully for {req.emp_id}.\n"
            f"  • Item: {req.item}\n"
            f"  • Priority: {req.priority}\n"
            f"  • Status: Open\n"
            f"  • Justification: {req.reason}"
        )

    def update_ticket_status(self, req: TicketStatusUpdate, ticket_id: str) -> str:
        """
        Update ticket lifecycle status (e.g. Open -> In Progress -> Resolved -> Closed).
        """
        for t in self.tickets:
            if t["ticket_id"].lower() == ticket_id.lower():
                old_status = t["status"]
                t["status"] = req.status
                t["updated_at"] = datetime.now(timezone.utc).isoformat()
                if req.resolution_notes:
                    t["resolution_notes"] = req.resolution_notes
                notes_msg = f" (Notes: {req.resolution_notes})" if req.resolution_notes else ""
                return f"Ticket [{ticket_id}] status transitioned: {old_status} -> {req.status}{notes_msg}."
        raise ValueError(f"Ticket '{ticket_id}' not found in Gyan Labs IT tracking system.")

    def list_tickets(
        self,
        employee_id: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        List IT tickets with multi-dimensional filtering.
        """
        results = self.tickets
        if employee_id:
            results = [t for t in results if t["emp_id"].lower() == employee_id.lower()]
        if status:
            results = [t for t in results if t["status"].lower() == status.lower()]
        if priority:
            results = [t for t in results if t.get("priority", "Medium").lower() == priority.lower()]
        return results

    def get_ticket_summary(self) -> Dict[str, Any]:
        """
        Summary metrics of active tickets.
        """
        counts = {"Open": 0, "In Progress": 0, "Resolved": 0, "Closed": 0, "Rejected": 0}
        for t in self.tickets:
            s = t.get("status", "Open")
            if s in counts:
                counts[s] += 1
        return {
            "total_tickets": len(self.tickets),
            "breakdown": counts
        }
