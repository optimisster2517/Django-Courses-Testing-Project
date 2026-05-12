from django.urls import path, include
from rest_framework.routers import DefaultRouter
from students.views import CourseViewSet, StudentViewSet

router = DefaultRouter()
router.register('courses', CourseViewSet, basename='course')
router.register('students', StudentViewSet, basename='student')

urlpatterns = [
    path('', include(router.urls)),
]
