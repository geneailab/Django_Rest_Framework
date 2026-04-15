from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from books.models import Books

# Create your tests here.

class APITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.book = Books.objects.create(
            title =  "Django for APIs",
            subtitle =  "Learn Django Framework",
            author = "William Vincent",
            isbn = "978173546720"
        )
    
    def test_api_listview(self):
        response = self.client.get(reverse("book_list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Books.objects.count(), 1)
        self.assertEqual(response.json()[0]["title"], self.book.title)