from django.urls import path
from api import views

urlpatterns = [
    path("list-create-book/",views.ListAddBook.as_view(),name="book"),
    path("book-detail/<int:book_id>", views.BookDetail.as_view()),
    path("book-update-delete/<int:pk>",views.BookDeleteUpdate.as_view()),
]