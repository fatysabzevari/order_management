from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Order, Role
from rest_framework import status

class OrderTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.manager = User.objects.create_user(username='manager', password='testpass')
        self.customer = User.objects.create_user(username='customer', password='testpass')
        Role.objects.create(user=self.manager, role='manager')
        Role.objects.create(user=self.customer, role='customer')
        self.order = Order.objects.create(customer=self.customer, product_name='Test Product', quantity=2, total_price=885.00, order_date='2025-08-17T12:00:00Z')

    def test_create_order(self):
        self.client.login(username='customer', password='testpass')
        response = self.client.post('/api/orders/', {'product_name': 'New Product', 'quantity': 1, 'total_price': 50.00})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_manager_view_all_orders(self):
        self.client.login(username='manager', password='testpass')
        response = self.client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_customer_view_own_orders(self):
        self.client.login(username='customer', password='testpass')
        response = self.client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_unauthorized_access(self):
        other_customer = User.objects.create_user(username='other', password='testpass')
        Role.objects.create(user=other_customer, role='customer')
        self.client.login(username='other', password='testpass')
        response = self.client.get(f'/api/orders/{self.order.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_update_order(self):
        self.client.login(username='customer', password='testpass')
        response = self.client.put(f'/api/orders/{self.order.id}/', {'product_name': 'Updated Product', 'quantity': 3, 'total_price': 150.00})
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_order(self):
        self.client.login(username='manager', password='testpass')
        response = self.client.delete(f'/api/orders/{self.order.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_filter_orders_by_price(self):
        self.client.login(username='manager', password='testpass')
        response = self.client.get('/api/orders/?total_price=885.00')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_filter_orders_by_date(self):
        self.client.login(username='manager', password='testpass')
        response = self.client.get('/api/orders/?order_date=2025-08-17T12:00:00Z')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)