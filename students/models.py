from django.db import models


class Student(models.Model):
    """Модель студента"""
    name = models.CharField(max_length=100, verbose_name='Имя студента')
    birth_date = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    
    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'
    
    def __str__(self):
        return self.name


class Course(models.Model):
    """Модель курса"""
    name = models.CharField(max_length=200, verbose_name='Название курса')
    students = models.ManyToManyField(
        Student,
        blank=True,
        related_name='courses',
        verbose_name='Студенты'
    )
    
    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'
    
    def __str__(self):
        return self.name
