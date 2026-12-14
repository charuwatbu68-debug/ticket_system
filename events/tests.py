from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Event


class EventPageTests(TestCase):
    def setUp(self):
        self.event = Event.objects.create(
            title="Live Night",
            description="A live music event",
            price=Decimal("950.00"),
            available_tickets=20,
        )

    def test_event_list_uses_shared_layout(self):
        response = self.client.get(reverse("event-home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "events/event_list.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "Live Night")
        self.assertContains(response, "site-footer")

    def test_event_detail_uses_shared_layout_and_links_to_order_form(self):
        response = self.client.get(
            reverse("event-detail", args=[self.event.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(
            response,
            reverse("order-create", args=[self.event.pk]),
        )
