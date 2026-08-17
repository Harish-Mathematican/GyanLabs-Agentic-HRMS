"""
Gyan Labs HRMS - Meeting & Calendar Coordination Subsystem
==========================================================
Manages intelligent meeting scheduling, double-booking conflict detection,
attendee distribution, and cancellation handling.
"""

from typing import List, Dict, Any, Optional
from collections import defaultdict
from datetime import datetime
from hrms.schemas import MeetingCreate, MeetingCancelRequest


class MeetingManager:
    def __init__(self):
        # emp_id -> list of meeting dicts
        self.meetings: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self._meeting_counter: int = 1

    def schedule_meeting(self, req: MeetingCreate) -> str:
        """
        Schedule a new calendar meeting with conflict checks for organizer and attendees.
        """
        dt_str = req.meeting_dt.isoformat()
        try:
            target_dt = datetime.fromisoformat(dt_str)
        except ValueError:
            raise ValueError("Invalid datetime format; please use standard ISO format (YYYY-MM-DDTHH:MM:SS).")

        emp_id = req.emp_id
        all_participants = list(set([emp_id] + req.attendees))

        # Check for conflicts for all participants
        for participant in all_participants:
            for existing in self.meetings[participant]:
                if existing["datetime"] == dt_str:
                    raise ValueError(
                        f"Scheduling Conflict: Participant '{participant}' already has a meeting "
                        f"('{existing['topic']}') scheduled at {dt_str}."
                    )

        meeting_id = f"M{self._meeting_counter:04d}"
        self._meeting_counter += 1

        meeting_record = {
            "meeting_id": meeting_id,
            "datetime": dt_str,
            "topic": req.topic,
            "organizer": emp_id,
            "attendees": req.attendees,
            "location_or_link": req.location_or_link or "Google Meet (Gyan Labs Workspace)"
        }

        # Add to organizer and all attendees calendars
        for participant in all_participants:
            self.meetings[participant].append(meeting_record)

        attendee_str = f" with {', '.join(req.attendees)}" if req.attendees else ""
        return (
            f"Meeting [{meeting_id}] scheduled successfully!\n"
            f"  • Topic: '{req.topic}'{attendee_str}\n"
            f"  • Date & Time: {req.meeting_dt.strftime('%A, %B %d, %Y at %I:%M %p')}\n"
            f"  • Location: {meeting_record['location_or_link']}"
        )

    def get_meetings(self, employee_id: str) -> List[Dict[str, Any]]:
        """
        Retrieve all scheduled meetings for an employee sorted chronologically.
        """
        user_meetings = self.meetings.get(employee_id, [])
        return sorted(user_meetings, key=lambda m: m["datetime"])

    def cancel_meeting(self, req: MeetingCancelRequest) -> str:
        """
        Cancel a meeting for an employee and all associated attendees.
        """
        emp_id = req.emp_id
        dt_str = req.meeting_dt.isoformat()
        original = list(self.meetings.get(emp_id, []))

        matching_meetings = [
            m for m in original
            if m["datetime"] == dt_str and (req.topic is None or m["topic"].lower() == req.topic.lower())
        ]

        if not matching_meetings:
            raise ValueError(f"No matching meeting found for {emp_id} at {dt_str} to cancel.")

        target_meeting = matching_meetings[0]
        all_participants = list(set([target_meeting["organizer"]] + target_meeting.get("attendees", [])))

        # Remove meeting from all participants
        for participant in all_participants:
            self.meetings[participant] = [
                m for m in self.meetings.get(participant, [])
                if m.get("meeting_id") != target_meeting.get("meeting_id")
            ]

        return (
            f"Cancelled meeting [{target_meeting.get('meeting_id')}] on "
            f"{req.meeting_dt.strftime('%b %d, %Y %I:%M %p')} ('{target_meeting['topic']}') "
            f"for all attendees."
        )
