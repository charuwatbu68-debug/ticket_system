from django.test import TestCase
from django.urls import reverse


class PaymentPageTests(TestCase):
    def test_checkout_uses_shared_layout(self):
        response = self.client.get(reverse("payments-checkout"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "payments/checkout.html")
        self.assertTemplateUsed(response, "base.html")
        self.assertContains(response, "PAYMENT SUCCESS")
