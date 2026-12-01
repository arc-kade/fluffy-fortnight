from todoapp.models import ToDos
from rest_framework import status
from api.serializers import ToDoSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

@api_view(["GET","POST"])
def CreateListTask(request):
    if request.method=="GET":
        tasks=ToDos.objects.all()
        serializer = ToDoSerializer(tasks,many=True)
        return Response(serializer.data)

    elif request.method=="POST":
        serializer = ToDoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET", "PUT", "DELETE","PATCH"])
def UpdateTask(request, pk):
    """
    Retrieve, update or delete a code snippet.
    """
    try:
        task = ToDos.objects.get(pk=pk)
    except ToDos.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = ToDoSerializer(task)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = ToDoSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "PATCH":
            serializer = ToDoSerializer(task, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)