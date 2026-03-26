from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Tour(models.Model):
    """Модель тура/экскурсии"""
    title = models.CharField('Название', max_length=200)
    description = models.TextField('Описание')
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    duration = models.CharField('Продолжительность', max_length=50)
    location = models.CharField('Место проведения', max_length=200)
    image = models.ImageField('Изображение', upload_to='tours/', blank=True, null=True)
    max_people = models.PositiveIntegerField('Максимальное количество участников')
    available_seats = models.PositiveIntegerField('Доступные места')
    date = models.DateTimeField('Дата и время проведения')
    is_active = models.BooleanField('Активен', default=True)
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    class Meta:
        verbose_name = 'Тур'
        verbose_name_plural = 'Туры'
        ordering = ['date']

    def __str__(self):
        return f"{self.title} - {self.date.strftime('%d.%m.%Y')}"

class Booking(models.Model):
    """Модель бронирования"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает оплаты'),
        ('paid', 'Оплачен'),
        ('cancelled', 'Отменен'),
        ('completed', 'Завершен'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, verbose_name='Тур')
    people_count = models.PositiveIntegerField('Количество человек')
    total_price = models.DecimalField('Общая стоимость', max_digits=10, decimal_places=2)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='pending')
    booking_date = models.DateTimeField('Дата бронирования', auto_now_add=True)
    contact_phone = models.CharField('Контактный телефон', max_length=20)
    comment = models.TextField('Комментарий', blank=True)

    class Meta:
        verbose_name = 'Бронирование'
        verbose_name_plural = 'Бронирования'
        ordering = ['-booking_date']

    def __str__(self):
        return f"{self.user.username} - {self.tour.title}"

    def save(self, *args, **kwargs):
        if not self.pk:
            self.total_price = self.tour.price * self.people_count
            self.tour.available_seats -= self.people_count
            self.tour.save()
        super().save(*args, **kwargs)