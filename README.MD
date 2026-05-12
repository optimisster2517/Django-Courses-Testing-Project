# Django Courses Testing Project

Проект предназначен для тестирования Django-приложения, связанного с управлением курсами и студентами.

---

# Структура проекта

```text
PythonProject6/
├── courses/                    # Конфигурация и настройки проекта
│   ├── __init__.py
│   ├── settings.py            # Основные настройки Django
│   ├── urls.py                # Главные маршруты URL
│   ├── wsgi.py
│   └── asgi.py
├── students/                   # Приложение для работы со студентами и курсами
│   ├── __init__.py
│   ├── models.py              # Модели Course и Student
│   ├── serializers.py         # DRF-сериализаторы
│   ├── views.py               # ViewSets приложения
│   ├── urls.py                # URL-маршруты приложения
│   ├── admin.py               # Конфигурация админ-панели
│   └── apps.py
├── tests/                      # Тестовая часть проекта
│   ├── __init__.py
│   └── students/
│       ├── __init__.py
│       └── test_courses_api.py  # Тесты API курсов
├── manage.py                   # Управление проектом Django
├── pytest.ini                  # Настройки pytest
└── requirements-dev.txt        # Список зависимостей
```

---

# Установка и запуск проекта

## 1. Установка зависимостей

```bash
pip install -r requirements-dev.txt
```

## 2. Выполнение миграций

```bash
python manage.py migrate
```

## 3. Создание суперпользователя (необязательно)

```bash
python manage.py createsuperuser
```

## 4. Запуск тестов

### Запуск всех тестов

```bash
pytest
```

### Запуск с подробным выводом

```bash
pytest -v
```

### Запуск конкретного теста

```bash
pytest tests/students/test_courses_api.py::test_create_course_success
```

---

# Описание тестов

## Основные тестовые сценарии

1. **test_get_course_retrieve** — получение курса по ID  
2. **test_get_courses_list** — получение полного списка курсов  
3. **test_filter_courses_by_id** — фильтрация курсов по идентификатору  
4. **test_filter_courses_by_name** — фильтрация по названию курса  
5. **test_create_course_success** — успешное создание курса  
6. **test_update_course_success** — успешное обновление данных курса  
7. **test_delete_course_success** — успешное удаление курса  

## Дополнительный тест

8. **test_max_students_per_course** — параметризованный тест ограничения количества студентов на курсе (19, 20, 21)

---

# API Endpoints

## Курсы

- `GET /api/v1/courses/` — список всех курсов
- `POST /api/v1/courses/` — создание нового курса
- `GET /api/v1/courses/{id}/` — получение курса по ID
- `PUT /api/v1/courses/{id}/` — полное обновление курса
- `PATCH /api/v1/courses/{id}/` — частичное обновление курса
- `DELETE /api/v1/courses/{id}/` — удаление курса

## Студенты

- `GET /api/v1/students/` — список студентов
- `POST /api/v1/students/` — создание студента
- `GET /api/v1/students/{id}/` — получение студента по ID
- `PUT /api/v1/students/{id}/` — полное обновление данных студента
- `PATCH /api/v1/students/{id}/` — частичное обновление студента
- `DELETE /api/v1/students/{id}/` — удаление студента

---

# Фильтрация данных

Поддерживается фильтрация курсов:

- По ID:

```text
/api/v1/courses/?id=1
```

- По названию:

```text
/api/v1/courses/?name=Python
```

---

# Запуск сервера разработки

```bash
python manage.py runserver
```

После запуска сервер будет доступен по адресу:

```text
http://127.0.0.1:8000/
```

---

# Работа с API через DRF

## Создание студента

Перейдите по адресу:

```text
http://127.0.0.1:8000/api/v1/students/
```

### Дальнейшие действия

1. Заполните форму в нижней части страницы
2. Выберите метод `POST`

---

## Создание курса

Адрес:

```text
http://127.0.0.1:8000/api/v1/courses/
```

### Дальнейшие действия

1. Укажите название курса
2. Используйте метод `POST`

---

## Привязка студентов к курсу

Адрес:

```text
http://127.0.0.1:8000/api/v1/courses/1/
```

### Действия

1. Выберите метод `PATCH`
2. Передайте следующий JSON:

```json
{
  "student_ids": [1, 2, 3]
}
```

---

# Администрирование

Админ-панель доступна по адресу:

```text
http://127.0.0.1:8000/admin/
```

---

# Используемые технологии

- Django 4.2+
- Django REST Framework 3.14+
- pytest 7.4+
- pytest-django 4.5+
- model-bakery 1.12+
- SQLite (используется для разработки)

---

# Дополнительная информация

- Все тесты используют декоратор `@pytest.mark.django_db`
- Для генерации тестовых данных применяется библиотека `model-bakery`
- Максимальное количество студентов на одном курсе — `20`
- Ограничение настраивается через:

```python
settings.MAX_STUDENTS_PER_COURSE
```

---

# ⚠️ Проблема с Django Admin

## Причина ошибки

Существует проблема совместимости между Django `4.2.27` и Python `3.14`.

При использовании виджетов `ManyToMany` возникает ошибка:

```text
'super' object has no attribute 'dicts' and no __dict__ for setting new attributes
```