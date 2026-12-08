from dataclasses import dataclass, replace
from enum import Enum


class Status(str, Enum):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    WAITING = "waiting"
    RESOLVED = "resolved"


@dataclass(frozen=True)
class Ticket:
    id: int
    student: str
    subject: str
    description: str
    status: Status = Status.NEW


def required_text(value: str, field: str, limit: int) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field} must be text")
    value = value.strip()
    if not value or len(value) > limit:
        raise ValueError(f"{field} must contain 1 to {limit} characters")
    return value


class TicketService:
    """Local prototype. Records live only for the lifetime of this object."""

    def __init__(self):
        self._tickets = {}
        self._next_id = 1

    def create(self, student: str, subject: str, description: str) -> Ticket:
        ticket = Ticket(
            self._next_id,
            required_text(student, "student", 100),
            required_text(subject, "subject", 120),
            required_text(description, "description", 2000),
        )
        self._tickets[ticket.id] = ticket
        self._next_id += 1
        return ticket

    def get(self, ticket_id: int) -> Ticket:
        if ticket_id not in self._tickets:
            raise ValueError("Ticket not found")
        return self._tickets[ticket_id]

    def list_for_student(self, student: str) -> list[Ticket]:
        student = required_text(student, "student", 100)
        return [t for t in self._tickets.values() if t.student == student]

    def update_status(self, ticket_id: int, status: str) -> Ticket:
        ticket = self.get(ticket_id)
        target = Status(status)
        allowed = {
            Status.NEW: {Status.IN_PROGRESS},
            Status.IN_PROGRESS: {Status.WAITING, Status.RESOLVED},
            Status.WAITING: {Status.IN_PROGRESS},
            Status.RESOLVED: set(),
        }
        if target not in allowed[ticket.status]:
            raise ValueError(f"Cannot change {ticket.status.value} to {target.value}")
        updated = replace(ticket, status=target)
        self._tickets[ticket_id] = updated
        return updated
