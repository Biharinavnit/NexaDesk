from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from helpdesk.forms import PublicTicketForm, TicketForm
from helpdesk.models import Queue, Ticket

User = get_user_model()


class SLATrackingAndOverdueTests(TestCase):
    def setUp(self):
        self.staff_user = User.objects.create_user(
            username="agent1",
            first_name="Alice",
            password="test-password",
            is_staff=True,
        )
        self.queue = Queue.objects.create(
            title="Support",
            slug="sup",
            allow_public_submission=True,
        )

    @override_settings(HELPDESK_SLA_BY_PRIORITY={1: 4, 3: 24})
    def test_sla_due_date_auto_calculated_from_priority_on_forms(self):
        before = timezone.now()
        staff_form = TicketForm(
            queue_choices=[(self.queue.id, self.queue.title)],
            data={
                "queue": self.queue.id,
                "title": "Critical outage",
                "body": "Service down",
                "submitter_email": "user@example.com",
                "priority": "1",
            },
        )
        self.assertTrue(staff_form.is_valid(), staff_form.errors)
        critical_ticket = staff_form.save(user=self.staff_user)
        self.assertIsNotNone(critical_ticket.due_date)
        delta_hours = (critical_ticket.due_date - before).total_seconds() / 3600.0
        self.assertAlmostEqual(delta_hours, 4.0, delta=0.2)

        public_form = PublicTicketForm(
            data={
                "queue": self.queue.id,
                "title": "Normal question",
                "body": "Need help",
                "submitter_email": "customer@example.com",
                "priority": "3",
            }
        )
        self.assertTrue(public_form.is_valid(), public_form.errors)
        normal_ticket = public_form.save(user=None)
        self.assertIsNotNone(normal_ticket.due_date)
        normal_hours = (normal_ticket.due_date - before).total_seconds() / 3600.0
        self.assertAlmostEqual(normal_hours, 24.0, delta=0.2)

    def test_ticket_is_overdue_property(self):
        now = timezone.now()
        overdue_open = Ticket.objects.create(
            title="Past due open",
            queue=self.queue,
            status=Ticket.OPEN_STATUS,
            due_date=now - timedelta(hours=2),
        )
        future_open = Ticket.objects.create(
            title="Future open",
            queue=self.queue,
            status=Ticket.OPEN_STATUS,
            due_date=now + timedelta(hours=5),
        )
        past_resolved = Ticket.objects.create(
            title="Past due resolved",
            queue=self.queue,
            status=Ticket.RESOLVED_STATUS,
            due_date=now - timedelta(hours=2),
        )

        self.assertTrue(overdue_open.is_overdue)
        self.assertFalse(future_open.is_overdue)
        self.assertFalse(past_resolved.is_overdue)

    def test_ticket_list_overdue_filter_and_badges(self):
        now = timezone.now()
        overdue_ticket = Ticket.objects.create(
            title="Overdue ticket",
            queue=self.queue,
            status=Ticket.OPEN_STATUS,
            due_date=now - timedelta(days=1),
        )
        Ticket.objects.create(
            title="On-time ticket",
            queue=self.queue,
            status=Ticket.OPEN_STATUS,
            due_date=now + timedelta(days=2),
        )

        self.client.force_login(self.staff_user)
        response = self.client.get(reverse("helpdesk:list"), {"overdue": "1"})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["overdue_only"])
        self.assertIn("due_date__lt", response.context["query_params"]["filtering"])

        dt_response = self.client.get(
            reverse(
                "helpdesk:datatables_ticket_list",
                args=[response.context["urlsafe_query"]],
            )
        )
        self.assertEqual(dt_response.status_code, 200)
        ids = [row["id"] for row in dt_response.json()["data"]]
        self.assertEqual(ids, [overdue_ticket.id])

        detail_response = self.client.get(
            reverse("helpdesk:view", args=[overdue_ticket.id])
        )
        self.assertContains(detail_response, "Overdue")


class AgentPerformanceReportTests(TestCase):
    def setUp(self):
        self.agent = User.objects.create_user(
            username="alice",
            first_name="Alice",
            password="test-password",
            is_staff=True,
        )
        self.queue = Queue.objects.create(title="Support", slug="sup")
        now = timezone.now()

        resolved = Ticket.objects.create(
            title="Resolved fast",
            queue=self.queue,
            assigned_to=self.agent,
            status=Ticket.RESOLVED_STATUS,
        )
        Ticket.objects.filter(pk=resolved.pk).update(
            created=now - timedelta(hours=10),
            modified=now,
        )

        Ticket.objects.create(
            title="Open overdue",
            queue=self.queue,
            assigned_to=self.agent,
            status=Ticket.OPEN_STATUS,
            due_date=now - timedelta(hours=3),
        )

    def test_agent_performance_report_index_and_output(self):
        self.client.force_login(self.agent)

        index_resp = self.client.get(reverse("helpdesk:report_index"))
        self.assertEqual(index_resp.status_code, 200)
        self.assertContains(index_resp, "Agent Performance")
        perf_rows = index_resp.context["agent_performance"]
        self.assertEqual(len(perf_rows), 1)
        self.assertEqual(perf_rows[0]["resolved"], 1)
        self.assertEqual(perf_rows[0]["open"], 1)
        self.assertEqual(perf_rows[0]["overdue"], 1)
        self.assertIn("10.0 hrs", perf_rows[0]["avg_resolution"])

        report_resp = self.client.get(
            reverse("helpdesk:run_report", kwargs={"report": "agentperformance"})
        )
        self.assertEqual(report_resp.status_code, 200)
        self.assertContains(report_resp, "Agent Performance Report")
        self.assertContains(report_resp, "10.0 hrs")
        self.assertContains(report_resp, "50.0%")
