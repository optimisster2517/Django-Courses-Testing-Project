from rest_framework import serializers
from django.conf import settings
from students.models import Course, Student


class StudentSerializer(serializers.ModelSerializer):
    """Сериализатор для студентов"""
    
    class Meta:
        model = Student
        fields = ['id', 'name', 'birth_date']


class CourseSerializer(serializers.ModelSerializer):
    """Сериализатор для курсов"""
    students = StudentSerializer(many=True, read_only=True)
    student_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Student.objects.all(),
        write_only=True,
        required=False,
        source='students'
    )
    
    class Meta:
        model = Course
        fields = ['id', 'name', 'students', 'student_ids']
    
    def validate_student_ids(self, value):
        """Проверка максимального количества студентов на курсе"""
        max_students = getattr(settings, 'MAX_STUDENTS_PER_COURSE', None)
        if max_students and len(value) > max_students:
            raise serializers.ValidationError(
                f'На курсе не может быть больше {max_students} студентов'
            )
        return value
