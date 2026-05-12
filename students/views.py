from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from students.models import Course, Student
from students.serializers import CourseSerializer, StudentSerializer


class CourseViewSet(viewsets.ModelViewSet):
    """ViewSet для работы с курсами"""
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['id', 'name']
    search_fields = ['name']


class StudentViewSet(viewsets.ModelViewSet):
    """ViewSet для работы со студентами"""
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['id', 'name']
    search_fields = ['name']
