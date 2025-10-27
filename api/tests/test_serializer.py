from rest_framework.test import APITestCase
from api.serializers import (UserSerializer)

class UserSerailizerTest(APITestCase):
    def test_user_serializer_valid(self):
        data = {
            'email':'test@gmail.com',
            'first_name':'Test',
            'last_name':'User',
            'contact':'1234567890'
        }
        
        serializer = UserSerializer(data=data,partial=True)
        
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.errors,{})
        