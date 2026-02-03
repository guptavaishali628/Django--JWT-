from django.shortcuts import render
from .models import Student
from django.shortcuts import get_object_or_404
from .serializers import StudentSerializer
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from django.http import Http404

# Create your views here.
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
class StuViewSet(viewsets.ViewSet):
    """
    Example empty viewset demonstrating the standard
    actions that will be handled by a router class.

    If you're using format suffixes, make sure to also include
    the `format=None` keyword argument for each action.
    """
    permission_classes = [IsAdminUser]
    def list(self, request):  # it means 'GET METHOD' without id  all code we will take from old one 
        stu_data= Student.objects.all()
        serializer = StudentSerializer(stu_data, many=True)
        return Response(serializer.data)

    def create(self, request): # it means 'POST METHOD' 
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            raise Http404

    def retrieve(self, request, pk=None): # it means 'GET METHOD' by id  
        stu_data = self.get_object(pk)
        serializer = StudentSerializer(stu_data)
        return Response(serializer.data)

    def update(self, request, pk=None): # it means 'PUT METHOD' 
        stu_data = self.get_object(pk)
        serializer = StudentSerializer(stu_data, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self, request, pk=None): # it means 'PATCH METHOD' 
        stu_data = self.get_object(pk)
        serializer = StudentSerializer(stu_data, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, pk=None):  # it means 'DELETE METHOD' 
        stu_data = self.get_object(pk)
        stu_data.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


#Note--> routers is a method in django to combine two url into one
