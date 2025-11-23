from django.db import models
from apps.common.models import BaseModel

# Create your models here.

# main_slider
class Slider(BaseModel):
    city = models.CharField(max_length=20, verbose_name='Город')
    population = models.BigIntegerField(verbose_name='Население')
    territory = models.BigIntegerField(verbose_name='Площадь территории')
    avg_price = models.IntegerField(verbose_name='Средняя цена недвижимости')
    background_image = models.ImageField(upload_to='slider/')

    def __str__(self):
        return self.city

    class Meta:
        verbose_name = 'Слайд'  #  название таблицы в ед.числе
        verbose_name_plural = 'Слайды'  #  название таблицы во множ.числе


# python manage.py makemigrations
# python manage.py migrate


class Direction(models.Model):
    city = models.CharField(max_length=20, verbose_name='Город')
    population = models.BigIntegerField(verbose_name='Население')
    territory = models.BigIntegerField(verbose_name='Площадь территории')
    avg_price = models.IntegerField(verbose_name='Средняя цена недвижимости')
    country = models.CharField(max_length=30, verbose_name='Страна')
    short_description = models.TextField(null=True, blank=True, verbose_name='Краткое описание')  # Null
    preview = models.ImageField(upload_to='directions/previews/', null=True, blank=True,
                                verbose_name='Заставка')

    def __str__(self):
        return f'{self.country} - {self.city}'

    class Meta:
        verbose_name = 'Направление'
        verbose_name_plural = 'Направления'

# Россия
# russia

# привет мир
# privet-mir
# products/1
# products/naushniki-air-pods/
class Destination(BaseModel):
    name = models.CharField(max_length=50, verbose_name='Заголовок', unique=True)
    slug = models.SlugField(null=True, verbose_name='Слаг')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Страна'
        verbose_name_plural = 'Страны'


class DirectionCity(BaseModel):
    name = models.CharField(max_length=30, verbose_name='Название')
    photo = models.ImageField(upload_to='directions/cities/', null=True, verbose_name='Фото')
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE,
                                  related_name='cities', verbose_name='Направление')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Город направления'
        verbose_name_plural = 'Города направления'


class DirectionTour(BaseModel):
    name = models.CharField(max_length=40, verbose_name='Название')
    photo = models.ImageField(upload_to='directions/tours/', verbose_name='Фото')
    price = models.IntegerField(verbose_name='Цена')
    total_people = models.IntegerField(verbose_name='Кол-во людей')
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE,
                                  related_name='tours', verbose_name='Направление', null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тур направления'
        verbose_name_plural = 'Туры направления'


class DirectionTourDeal(BaseModel):
    name = models.CharField(max_length=40, verbose_name='Название')
    direction_tour = models.ForeignKey(DirectionTour, on_delete=models.CASCADE,
                                       related_name='deals')

    def __str__(self):
        return self.name

# DestinationTour
# name
# photo
# days
# description
# promotion_text
# destination

# строковое представление
# class Meta

# отправить в базу данных
# зарегистрировать в админ панели

class DestinationTour(BaseModel):
    name = models.CharField(max_length=100, verbose_name='Название')
    photo = models.ImageField(upload_to='destinations/photos/', verbose_name='Фото')
    days = models.IntegerField(verbose_name='Длительность')
    description = models.TextField(verbose_name='Краткое описание')
    promotion_text = models.CharField(max_length=100, verbose_name='Акция', null=True, blank=True)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE,
                                    related_name='tours', verbose_name='Страна')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Тур страны'
        verbose_name_plural = 'Туры страны'


class Reservation(BaseModel):
    username = models.CharField(max_length=50, verbose_name='Имя пользователя')
    phone_number = models.CharField(max_length=15, verbose_name='Номер телефона')
    number_of_guests = models.IntegerField(verbose_name='Количество отдыхающих')
    check_in = models.DateField(verbose_name='Время отправки')
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE,
                                    verbose_name='Страна')

    def __str__(self):
        return f'{self.username} - {self.destination.name}'

    class Meta:
        verbose_name = 'Бронь'
        verbose_name_plural = 'Брони'

# Reservation
# username
# phone_number
# number_of_guests
# check_in DateField
# destination

# строковое представление
# class Meta