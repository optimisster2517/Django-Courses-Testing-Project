import pytest
from rest_framework.test import APIClient
from rest_framework import status
from model_bakery import baker
from students.models import Course, Student


# ============ Фикстуры ============

@pytest.fixture
def api_client():
    """Фикстура для API клиента"""
    return APIClient()


@pytest.fixture
def course_factory():
    """Фикстура для фабрики курсов"""
    def factory(*args, **kwargs):
        return baker.make(Course, *args, **kwargs)
    return factory


@pytest.fixture
def student_factory():
    """Фикстура для фабрики студентов"""
    def factory(*args, **kwargs):
        return baker.make(Student, *args, **kwargs)
    return factory


# ============ Основные тест-кейсы ============

@pytest.mark.django_db
def test_get_course_retrieve(api_client, course_factory):
    """Проверка получения первого курса (retrieve-логика)"""
    # Создаем курс через фабрику
    course = course_factory(name="Python для начинающих")
    
    # Строим URL и делаем запрос
    url = f'/api/v1/courses/{course.id}/'
    response = api_client.get(url)
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_200_OK
    
    # Проверяем, что вернулся именно тот курс, который запрашивали
    data = response.json()
    assert data['id'] == course.id
    assert data['name'] == course.name


@pytest.mark.django_db
def test_get_courses_list(api_client, course_factory):
    """Проверка получения списка курсов (list-логика)"""
    # Создаем несколько курсов через фабрику
    courses = course_factory(_quantity=3)
    
    # Делаем запрос на получение списка
    url = '/api/v1/courses/'
    response = api_client.get(url)
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_200_OK
    
    # Проверяем, что вернулись все созданные курсы
    data = response.json()
    assert len(data) == 3


@pytest.mark.django_db
def test_filter_courses_by_id(api_client, course_factory):
    """Проверка фильтрации списка курсов по id"""
    # Создаем несколько курсов
    course1 = course_factory(name="Django")
    course2 = course_factory(name="Flask")
    course3 = course_factory(name="FastAPI")
    
    # Фильтруем по ID первого курса
    url = '/api/v1/courses/'
    response = api_client.get(url, data={'id': course1.id})
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_200_OK
    
    # Проверяем результат фильтрации
    data = response.json()
    assert len(data) == 1
    assert data[0]['id'] == course1.id
    assert data[0]['name'] == course1.name


@pytest.mark.django_db
def test_filter_courses_by_name(api_client, course_factory):
    """Проверка фильтрации списка курсов по name"""
    # Создаем курсы с разными названиями
    course1 = course_factory(name="Python Basics")
    course2 = course_factory(name="Advanced Python")
    course3 = course_factory(name="JavaScript")
    
    # Фильтруем по имени
    url = '/api/v1/courses/'
    response = api_client.get(url, data={'name': 'Python Basics'})
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_200_OK
    
    # Проверяем результат фильтрации
    data = response.json()
    assert len(data) == 1
    assert data[0]['name'] == 'Python Basics'


@pytest.mark.django_db
def test_create_course_success(api_client):
    """Тест успешного создания курса"""
    # Готовим данные для создания курса
    url = '/api/v1/courses/'
    course_data = {
        'name': 'Новый курс по Django'
    }
    
    # Делаем POST-запрос
    response = api_client.post(url, data=course_data, format='json')
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_201_CREATED
    
    # Проверяем, что курс создался с правильными данными
    data = response.json()
    assert data['name'] == course_data['name']
    assert 'id' in data


@pytest.mark.django_db
def test_update_course_success(api_client, course_factory):
    """Тест успешного обновления курса"""
    # Создаем курс через фабрику
    course = course_factory(name="Старое название")
    
    # Готовим данные для обновления
    url = f'/api/v1/courses/{course.id}/'
    updated_data = {
        'name': 'Новое название курса'
    }
    
    # Делаем PUT-запрос
    response = api_client.put(url, data=updated_data, format='json')
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_200_OK
    
    # Проверяем, что данные обновились
    data = response.json()
    assert data['name'] == updated_data['name']
    assert data['id'] == course.id


@pytest.mark.django_db
def test_delete_course_success(api_client, course_factory):
    """Тест успешного удаления курса"""
    # Создаем курс через фабрику
    course = course_factory(name="Курс для удаления")
    
    # Делаем DELETE-запрос
    url = f'/api/v1/courses/{course.id}/'
    response = api_client.delete(url)
    
    # Проверяем код ответа
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Проверяем, что курс действительно удален
    response_get = api_client.get(url)
    assert response_get.status_code == status.HTTP_404_NOT_FOUND


# ============ Дополнительное задание ============

@pytest.mark.django_db
@pytest.mark.parametrize('students_count,expected_status', [
    (19, status.HTTP_200_OK),  # Успешное добавление (в пределах лимита)
    (20, status.HTTP_200_OK),  # Граничное значение (успех)
    (21, status.HTTP_400_BAD_REQUEST),  # Превышение лимита (неудача)
])
def test_max_students_per_course(api_client, course_factory, student_factory, settings, students_count, expected_status):
    """Тест проверки ограничения на максимальное число студентов на курсе"""
    # Устанавливаем лимит в 20 студентов
    settings.MAX_STUDENTS_PER_COURSE = 20
    
    # Создаем курс
    course = course_factory(name="Тестовый курс")
    
    # Создаем студентов
    students = student_factory(_quantity=students_count)
    
    # Пытаемся привязать студентов к курсу
    url = f'/api/v1/courses/{course.id}/'
    student_ids = [student.id for student in students]
    
    response = api_client.patch(
        url,
        data={'student_ids': student_ids},
        format='json'
    )
    
    # Проверяем ожидаемый код ответа
    assert response.status_code == expected_status
    
    # Дополнительная проверка для успешных случаев
    if expected_status == status.HTTP_200_OK:
        course.refresh_from_db()
        assert course.students.count() == students_count
