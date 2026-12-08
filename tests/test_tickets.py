import unittest
from dataclasses import FrozenInstanceError
from campushelp.tickets import TicketService, Status


class TicketTests(unittest.TestCase):
    def setUp(self):
        self.service = TicketService()

    def create(self, student="student-1"):
        return self.service.create(student, "Довідка", "Потрібна довідка про навчання")

    def test_create_normalizes_text(self):
        ticket = self.service.create(" student-1 ", " Довідка ", " Опис ")
        self.assertEqual((ticket.student, ticket.subject, ticket.description),
                         ("student-1", "Довідка", "Опис"))
        self.assertEqual(ticket.status, Status.NEW)

    def test_ids_are_unique(self):
        self.assertEqual([self.create().id for _ in range(3)], [1, 2, 3])

    def test_blank_fields_are_rejected(self):
        for index in range(3):
            with self.subTest(index=index):
                args = ["student-1", "Subject", "Description"]
                args[index] = " \t\n"
                with self.assertRaises(ValueError):
                    self.service.create(*args)
        self.assertEqual(self.create().id, 1)

    def test_field_limits(self):
        for index, limit in enumerate([100, 120, 2000]):
            with self.subTest(index=index):
                args = ["student-1", "Subject", "Description"]
                args[index] = "a" * (limit + 1)
                with self.assertRaises(ValueError):
                    self.service.create(*args)

    def test_non_text_is_rejected(self):
        with self.assertRaises(ValueError):
            self.service.create(None, "Subject", "Description")

    def test_student_filter(self):
        own = self.create()
        self.create("student-2")
        self.assertEqual(self.service.list_for_student(" student-1 "), [own])
        self.assertEqual(self.service.list_for_student("unknown"), [])

    def test_unknown_id(self):
        with self.assertRaisesRegex(ValueError, "Ticket not found"):
            self.service.get(99)

    def test_ticket_cannot_be_changed_outside_service(self):
        ticket = self.create()
        with self.assertRaises(FrozenInstanceError):
            ticket.student = "student-2"

    def test_complete_workflow(self):
        ticket = self.create()
        for status in [Status.IN_PROGRESS, Status.WAITING,
                       Status.IN_PROGRESS, Status.RESOLVED]:
            self.assertEqual(self.service.update_status(ticket.id, status).status, status)

    def test_skip_to_resolved_is_rejected(self):
        ticket = self.create()
        with self.assertRaises(ValueError):
            self.service.update_status(ticket.id, "resolved")
        self.assertEqual(self.service.get(ticket.id).status, Status.NEW)

    def test_unknown_status_is_rejected(self):
        ticket = self.create()
        with self.assertRaises(ValueError):
            self.service.update_status(ticket.id, "missing")

    def test_resolved_ticket_cannot_be_reopened(self):
        ticket = self.create()
        self.service.update_status(ticket.id, "in_progress")
        self.service.update_status(ticket.id, "resolved")
        with self.assertRaises(ValueError):
            self.service.update_status(ticket.id, "in_progress")


if __name__ == "__main__":
    unittest.main()
