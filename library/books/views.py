from django.views.generic import ListView
from .models import Books

# Create your views here.
class BookListView(ListView):
    model = Books
    template_name = "books/book_list.html"
    context_object_name = "book_list"