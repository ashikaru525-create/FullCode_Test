from django.db import models
from django.contrib.auth.models import User  # Стандартный пользователь Django


class Course(models.Model):
    LEVEL_CHOICES = (
        ('beginner', 'Начинающий'),
        ('intermediate', 'Средний'),
        ('advanced', 'Продвинутый'),
    )

    title = models.CharField(max_length=200, verbose_name='Название курса')
    description = models.TextField(verbose_name='Описание курса')
    duration_months = models.IntegerField(verbose_name='Продолжительность (месяцы)')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Стоимость курса')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, verbose_name='Уровень сложности')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    max_students = models.IntegerField(default=20, verbose_name='Максимальное количество студентов')
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Преподаватель')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Курс'
        verbose_name_plural = 'Курсы'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Student(models.Model):
    STATUS_CHOICES = (
        ('active', 'Активный'),
        ('paused', 'Приостановил'),
        ('completed', 'Завершил'),
        ('expelled', 'Отчислен'),
    )

    first_name = models.CharField(max_length=100, verbose_name='Имя')
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    email = models.EmailField(unique=True, verbose_name='Электронная почта')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Курс')
    start_date = models.DateField(verbose_name='Дата начала обучения')
    end_date = models.DateField(null=True, blank=True, verbose_name='Дата окончания обучения')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active', verbose_name='Статус студента')
    payment_status = models.CharField(max_length=50, default='не оплачено', verbose_name='Статус оплаты')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата регистрации')

    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons', verbose_name='Курс')
    title = models.CharField(max_length=200, verbose_name='Название урока')
    description = models.TextField(verbose_name='Описание урока')
    date_time = models.DateTimeField(verbose_name='Дата и время проведения')
    duration_minutes = models.IntegerField(verbose_name='Продолжительность (минуты)')
    is_completed = models.BooleanField(default=False, verbose_name='Урок завершен')

    class Meta:
        verbose_name = 'Урок'
        verbose_name_plural = 'Уроки'
        ordering = ['date_time']

    def __str__(self):
        return f"{self.title} - {self.course.title}"


class Payment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name='Студент')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name='Курс')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма платежа')
    payment_date = models.DateField(auto_now_add=True, verbose_name='Дата оплаты')
    payment_method = models.CharField(max_length=50, verbose_name='Способ оплаты')
    is_confirmed = models.BooleanField(default=False, verbose_name='Платеж подтвержден')

    class Meta:
        verbose_name = 'Платеж'
        verbose_name_plural = 'Платежи'
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.student.first_name} - {self.amount}"


class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'Присутствовал'),
        ('absent', 'Отсутствовал'),
        ('late', 'Опоздал'),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name='Студент')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, verbose_name='Урок')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='Статус посещаемости')
    notes = models.TextField(blank=True, verbose_name='Заметки преподавателя')

    class Meta:
        verbose_name = 'Посещаемость'
        verbose_name_plural = 'Посещаемость'
        ordering = ['lesson']

    def __str__(self):
        return f"{self.student.first_name} - {self.status}"
