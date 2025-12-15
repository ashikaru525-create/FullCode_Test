from django.db import models


class Bid(models.Model):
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


class Logo(models.Model):
    img = models.ImageField(upload_to="Логотип",verbose_name="Логотипы")
    description = models.CharField(max_length=35, verbose_name="Название логотип")

    class Meta:
        verbose_name = 'Логотипы'
        verbose_name_plural = 'Логотип'


class Services(models.Model):
    title = models.CharField(max_length=220, verbose_name="Название услуги")
    description = models.TextField(verbose_name="Описание")
    img = models.ImageField(upload_to="Услуги", verbose_name="Изображение")

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'


class Project(models.Model):
    title = models.CharField(max_length=250, verbose_name="Название проекта")
    description = models.TextField(blank=True, verbose_name="Описание")
    img = models.ImageField(upload_to="Проекты", verbose_name="Изображение")

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'


class Founder(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя")
    position = models.CharField(max_length=100, default="Основатель", verbose_name="Должность")
    img = models.ImageField(upload_to="Основатели", verbose_name="Фото")
    description = models.CharField(max_length=500, blank=True, verbose_name="Описание")

    class Meta:
        verbose_name = 'Основатель'
        verbose_name_plural = 'Основатели'


class Team(models.Model):
    img = models.ImageField(upload_to="Команда", verbose_name="Фото")
    name = models.CharField(max_length=60, verbose_name="Имя участника команды")
    description = models.TextField(verbose_name="Описание")

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команды"


class News(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название компании")
    descriptions = models.TextField(verbose_name="Описание")
    name1 = models.CharField(max_length=100, verbose_name="Все прова защишены")
    name2 = models.CharField(max_length=100, verbose_name="Услуги")
    name3 = models.CharField(max_length=100, verbose_name="АЙти Школа")
    name4 = models.CharField(max_length=100, verbose_name="Проекты")
    name5 = models.CharField(max_length=100, verbose_name="Команда")
    img = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img2 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img3 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")
    img4 = models.ImageField(upload_to='Иконки',verbose_name="Иконки")

    class Meta:
        verbose_name = 'О компании'
        verbose_name_plural = 'О компании'



