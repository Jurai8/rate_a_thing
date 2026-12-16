from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import User

# Create your tests here.
class UserTests(APITestCase):
    def test_create_user(self):
        """
        Ensure we can create a new user object.
        """
        url = reverse('registration')
        data = {
            'username': 'Charles',
            'password': 'Oathbringer4@',
            'email': 'charlie.mutsh@gmail.com'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)

       
        user = User.objects.get(username='Charles')
        self.assertEqual(user.username, 'Charles')
        self.assertEqual(user.email, 'charlie.mutsh@gmail.com')
        self.assertTrue(user.check_password('Oathbringer4@'))
        self.assertNotIn('password', response.data)

    def test_login_user(self):
        user = User.objects.create_user(
            username = 'Charles',
            email = 'charlie.mutsh@gmail.com',
            password = 'Oathbringer4@'
        )

        url = reverse('login')
        data = {
            'username': 'Charles',
            'password': 'Oathbringer4@'
        }

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['user_id'], str(user.id))
        self.assertEqual(self.client.session['_auth_user_id'], str(user.id))

    def test_fail_create_user(self):
            ...




 