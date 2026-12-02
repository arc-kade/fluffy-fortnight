from django.shortcuts import render
from api.models import Books
from rest_framework.generics import ListCreateAPIView, RetrieveAPIView,RetrieveUpdateDestroyAPIView
from api.serializer import BookSerializer
# Create your views here.

class ListAddBook(ListCreateAPIView):
    serializer_class=BookSerializer
    queryset=Books.objects.all()

class BookDetail(RetrieveAPIView):
    serializer_class=BookSerializer
    queryset=Books.objects.all()
    lookup_url_kwarg="book_id"

class BookDeleteUpdate(RetrieveUpdateDestroyAPIView):
    serializer_class=BookSerializer
    queryset=Books.objects.all()
    