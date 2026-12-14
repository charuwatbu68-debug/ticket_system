from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from events.models import Event
from .models import Order


class OrderPageTests(TestCase):
    def setUp(self):
        self.event = Event.objects.create(
            title="Live Night",
            description="A live music event",
            price=Decimal("950.00"),
            available_tickets=20,
        )

    def test_order_form_uses_shared_layout(self):
        response = self.client.get(
            reverse("order-create", args=[self.event.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "orders/order_form.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "จองบัตรคอนเสิร์ต")

    def test_successful_order_shows_confirmation_and_updates_stock(self):
        response = self.client.post(
            reverse("order-create", args=[self.event.pk]),
            {
                "customer_email": "fan@example.com",
                "quantity": 2,
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "orders/order_success.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "ORDER CONFIRMED")
        self.assertEqual(
            Event.objects.get(pk=self.event.pk).available_tickets,
            18,
        )
        order = Order.objects.get()
        self.assertEqual(order.events, self.event)
        self.assertContains(
            response,
            reverse("payments-checkout"),
        )
