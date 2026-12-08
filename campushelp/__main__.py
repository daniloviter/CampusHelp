from campushelp.tickets import TicketService


def main():
    service = TicketService()
    ticket = service.create("student-1", "Довідка", "Потрібна довідка про навчання")
    print(f"Created #{ticket.id}: {ticket.subject} [{ticket.status.value}]")
    ticket = service.update_status(ticket.id, "in_progress")
    print(f"Updated #{ticket.id}: {ticket.status.value}")
    ticket = service.update_status(ticket.id, "resolved")
    print(f"Updated #{ticket.id}: {ticket.status.value}")
    print(f"Student tickets: {len(service.list_for_student('student-1'))}")


if __name__ == "__main__":
    main()
