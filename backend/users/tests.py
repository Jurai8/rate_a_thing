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

