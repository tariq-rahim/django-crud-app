from django.shortcuts import render
from rest_framework import viewsets
from api.models import Student
from api.serializers import StudentSerializer



class StudentViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows students to be viewed or edited.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
