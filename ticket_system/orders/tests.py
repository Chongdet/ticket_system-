from decimal import Decimal
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse
from events.models import Category, Event
from orders.models import Order


class TicketFlashLab5Tests(TestCase):
    def setUp(self):
        self.cat_rock = Category.objects.create(name="Rock Concert")
        self.cat_pop = Category.objects.create(name="T-Pop Festival")
        self.event_rock = Event.objects.create(
            category=self.cat_rock,
            title="Bodyslam Live in Arena",
            description="คอนเสิร์ตใหญ่เต็มรูปแบบ",
            price=Decimal("2500.00"),
            available_tickets=50,
        )
        self.event_pop = Event.objects.create(
            category=self.cat_pop,
            title="Ubon Music Fest 2026",
            description="เทศกาลดนตรีฤดูหนาว",
            price=Decimal("1200.00"),
            available_tickets=5,
        )

    def test_static_css_exists(self):
        self.assertIsNotNone(finders.find('css/style.css'))

    def test_event_list_view_uses_select_related_and_renders(self):
        with self.assertNumQueries(1):
            response = self.client.get(reverse('event-home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '/static/css/style.css')
        self.assertContains(response, 'Rock Concert')
        self.assertContains(response, 'T-Pop Festival')
        self.assertContains(response, 'Bodyslam Live in Arena')
        self.assertContains(response, 'Ubon Music Fest 2026')

    def test_event_detail_view_and_sold_out_state(self):
        response = self.client.get(reverse('event-detail', args=[self.event_pop.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'ดำเนินการสั่งซื้อตั๋ว')

        self.event_pop.available_tickets = 0
        self.event_pop.save()
        sold_out_resp = self.client.get(reverse('event-detail', args=[self.event_pop.pk]))
        self.assertContains(sold_out_resp, 'บัตรจำหน่ายหมดแล้ว (Sold Out)')

    def test_order_validation_exceeds_stock_and_zero_quantity(self):
        url = reverse('order-create', args=[self.event_pop.pk])

        # Exceeds stock: 10 > 5
        resp_over = self.client.post(url, {
            'customer_email': 'test@example.com',
            'quantity': 10,
        })
        self.assertEqual(resp_over.status_code, 200)
        self.assertContains(resp_over, 'ขออภัย บัตรคงเหลือไม่เพียงพอ (เหลือเพียง 5 ใบ)')
        self.assertEqual(Order.objects.count(), 0)
        self.event_pop.refresh_from_db()
        self.assertEqual(self.event_pop.available_tickets, 5)

        # Quantity <= 0
        resp_zero = self.client.post(url, {
            'customer_email': 'test@example.com',
            'quantity': 0,
        })
        self.assertEqual(resp_zero.status_code, 200)
        self.assertContains(resp_zero, 'จำนวนตั๋วต้องมากกว่า 0 ใบ')
        self.assertEqual(Order.objects.count(), 0)

    def test_order_creation_deducts_stock_and_redirects_prg(self):
        url = reverse('order-create', args=[self.event_pop.pk])
        response = self.client.post(url, {
            'customer_email': 'fan@example.com',
            'quantity': 2,
        })
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.first()
        self.assertRedirects(response, reverse('order-success', args=[order.id]))

        self.event_pop.refresh_from_db()
        self.assertEqual(self.event_pop.available_tickets, 3)

        success_resp = self.client.get(reverse('order-success', args=[order.id]))
        self.assertEqual(success_resp.status_code, 200)
        self.assertContains(success_resp, '2400.00')
        self.assertContains(success_resp, 'fan@example.com')
        self.assertContains(success_resp, reverse('payment-checkout'))

    def test_payment_checkout_page(self):
        resp = self.client.get(reverse('payment-checkout'))
        self.assertEqual(resp.status_code, 200)
