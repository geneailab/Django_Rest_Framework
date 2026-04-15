from rest_framework import serializers
from books.models import Books

# create your serializers here.
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Books
        fields = ["title", "subtitle", "author", "isbn"]