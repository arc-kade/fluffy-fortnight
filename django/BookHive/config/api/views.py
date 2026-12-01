from django.shortcuts import render
from api.models import Books
from api.serializer import ListCreateAPIView
# Create your views here.

class ListAddBook(ListCreateAPIView):
    serializer_class=BookSerializer
    queryset=Books.objects.all()
    