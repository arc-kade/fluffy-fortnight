from django.urls import path

from api import views

urlpatterns =[
    path("list-create-task/",views.CreateListTask),
    path("update-delete-task/",views.UpdateTask),
]