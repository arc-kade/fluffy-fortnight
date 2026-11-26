from django.shortcuts import render
from todoapp.models import ToDos
from api.serializers import ToDoSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["GET"])
def CreateListTask(request):
    if request.method=="GET":
        tasks=ToDos.all()
        serializer=ToDoSerializer(tasks,many=True)
        return Response(serializer.data)

    
# Create your views here.