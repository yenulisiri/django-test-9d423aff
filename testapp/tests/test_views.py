from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation1 = Calculation.objects.create(input_1=5.0, input_2=3.0, operation='add')

    def test_get_endpoint(self):
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1) # One calculation created in setUp
        self.assertEqual(response.data[0]['input_1'], '5.0000000000')  # Serializer returns strings

    def test_post_endpoint(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 5.0,
            'input_2': 3.0,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 2) # One from setUp, one created here
        self.assertEqual(Calculation.objects.last().result, 8.0)

    def test_get_detail_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input_1'], '5.0000000000')

    def test_put_detail_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {
            'input_1': 10.0,
            'input_2': 2.0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.calculation1.refresh_from_db() # Refresh from db to get updates
        self.assertEqual(self.calculation1.input_1, 10.0)
        self.assertEqual(self.calculation1.result, 5.0)

    def test_delete_detail_endpoint(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_validation_error(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 5.0,
            'input_2': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Cannot divide by zero.')

    def test_put_endpoint_validation_error(self):
        url = reverse('calculation-detail', args=[self.calculation1.pk])
        data = {
            'input_1': 5.0,
            'input_2': 0.0,
            'operation': 'divide'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Cannot divide by zero.')