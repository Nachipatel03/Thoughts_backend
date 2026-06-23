from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model

User = get_user_model()

class AuthTests(APITestCase):
    def test_registration_success(self):
        url = reverse('register')
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'strongpassword123',
            'role': 'USER'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('tokens', response.data)
        self.assertIn('access', response.data['tokens'])
        self.assertIn('refresh', response.data['tokens'])
        self.assertEqual(response.data['user']['username'], 'newuser')
        self.assertEqual(response.data['user']['role'], 'USER')

    def test_registration_ignores_role_input(self):
        url = reverse('register')
        data = {
            'username': 'newuser2',
            'email': 'newuser2@example.com',
            'password': 'strongpassword123',
            'role': 'ADMIN'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['user']['role'], 'USER')


    def test_login_success(self):
        # Create user first
        user = User.objects.create_user(
            username='existinguser',
            email='existing@example.com',
            password='password123',
            role='MODERATOR'
        )
        url = reverse('login')
        data = {
            'email': 'existing@example.com',
            'password': 'password123'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('tokens', response.data)
        self.assertIn('access', response.data['tokens'])
        self.assertEqual(response.data['user']['username'], 'existinguser')
        self.assertEqual(response.data['user']['role'], 'MODERATOR')

    def test_login_failure(self):
        url = reverse('login')
        data = {
            'email': 'nonexistent@example.com',
            'password': 'wrongpassword'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
