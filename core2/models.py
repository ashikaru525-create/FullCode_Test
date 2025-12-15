from django.db import models

class Bid2(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    numbers = models.CharField(max_length=20, verbose_name="Номер телефона")
    description = models.TextField(verbose_name="Расскажите какой курс вас интересует?")
    is_paid = models.BooleanField(
        default=False,
        verbose_name="Нажимая кнопку «Отправить», вы соглашаетесь со всеми условиями"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'


class Courses(models.Model):
    LANGUAGES = [
        ('java', 'JavaScript'),
        ('python', 'Python'),
    ]
    language = models.CharField(max_length=20, choices=LANGUAGES, verbose_name="Какой язык обучение")
    discount = models.CharField(max_length=30, verbose_name="Скидка")
    started_at = models.DateField(verbose_name="Запуск курса")
    ended_at = models.DateField(verbose_name="Длительность курса")

    class Meta:
        verbose_name = 'Ближайший курс'
        verbose_name_plural = 'Ближайшие курсы'


class Student(models.Model):
    LANGUAGES = [
        ('java', 'JavaScript'),
        ('python', 'Python'),
    ]
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    age = models.PositiveIntegerField(verbose_name="Возраст")
    language = models.CharField(max_length=20, choices=LANGUAGES, verbose_name="Какой язык обучение")
    started_at = models.DateField(verbose_name="Когда начал обучение")
    ended_at = models.DateField(verbose_name="Когда закончится обучение")
    is_paid = models.BooleanField(default=False, verbose_name="Оплатил или нет")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'


class JobRequest(models.Model):
    HUMAN_CHOICES = [
        ('student', 'Студент'),
        ('worker', 'Работник'),
        ('manager', 'Менеджер'),
        ('other', 'Другое'),
    ]

    number = models.CharField(max_length=20, verbose_name='Номер телефона')
    email = models.EmailField(verbose_name='Почта')
    Human = models.CharField(
        max_length=150,
        choices=HUMAN_CHOICES,
        verbose_name='Кем хотите устроиться'
    )
    test = models.BooleanField(default=False, verbose_name='Опыт работы')
    money = models.CharField(max_length=150, verbose_name='Сколько хотите получать?')
    interest = models.TextField(null=True, blank=True, verbose_name='Что интересует')

    class Meta:
        verbose_name = 'заявка на работу'
        verbose_name_plural = 'заявки на работу'

    def __str__(self):
        return self.number


class News2(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название компании")
    descriptions = models.TextField(verbose_name="Описание")
    name1 = models.CharField(max_length=100, verbose_name="Все прова защишены")
    name3 = models.CharField(max_length=100, verbose_name="IT-разработка")
    name5 = models.CharField(max_length=100, verbose_name="Курсы")
    img = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img2 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img3 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img4 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")

    class Meta:
        verbose_name = 'О нас'
        verbose_name_plural = 'О нас'


class Contact(models.Model):
    company = models.CharField(max_length=200, verbose_name="Название компании")
    phone = models.CharField(max_length=20, verbose_name="Номер телефона")
    email = models.EmailField(verbose_name="Электронная почта")
    address = models.CharField(max_length=255, verbose_name="Адрес")
    logo = models.ImageField(upload_to='logos/', verbose_name="Логотип компании")

    def __str__(self):
        return self.company

    class Meta:
        verbose_name = 'Контакты Компании'
        verbose_name_plural = 'Контакты Компании'


from django.db import models

class Worker(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    age = models.PositiveIntegerField(verbose_name="Возраст")
    job_title = models.CharField(max_length=150, verbose_name="Кем он работает")
    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Зарплата"
    )
    started_at = models.DateField(verbose_name="Когда начал работать")

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.job_title}"

    class Meta:
        verbose_name = 'Работа'
        verbose_name_plural = 'Работы'


class Certificate(models.Model):
    first_name = models.CharField(max_length=255, verbose_name="Сертификат")
    description = models.TextField(verbose_name="О сертификате")
    img =models.ImageField(verbose_name="Фото сертификата")


