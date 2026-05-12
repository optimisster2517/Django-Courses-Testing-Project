from django.contrib import admin
from students.models import Course, Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'birth_date']
    search_fields = ['name']
    list_filter = ['birth_date']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'get_students_count']
    search_fields = ['name']
    # Используем raw_id_fields вместо filter_horizontal для совместимости
    raw_id_fields = ['students']
    
    def get_students_count(self, obj):
        return obj.students.count()
    get_students_count.short_description = 'Количество студентов'
