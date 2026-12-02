from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView

from .models import Book


def home(request):
    return render(request, 'home.html')


def book_index(request):
    books = Book.objects.all()
    return render(request, 'books/index.html', {'books': books})


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    return render(request, 'books/detail.html', {'book': book})


class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')


class BookCreate(CreateView):
    model = Book
    fields = ['title', 'author', 'description']
    template_name = 'books/book_form.html'


class BookUpdate(UpdateView):
    model = Book
    fields = ['title', 'author', 'description']
    pk_url_kwarg = 'book_id'
    template_name = 'books/book_form.html'


class BookDelete(DeleteView):
    model = Book
    pk_url_kwarg = 'book_id'
    success_url = reverse_lazy('book-index')
    template_name = 'books/book_confirm_delete.html'
