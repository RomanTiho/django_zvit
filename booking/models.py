from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
import uuid


class Room(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва номера")
    description = models.TextField(verbose_name="Опис")
    capacity_adults = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name="Місткість (дорослі)"
    )
    capacity_children = models.PositiveIntegerField(
        default=0,
        validators=[MaxValueValidator(5)],
        verbose_name="Місткість (діти)"
    )
    bed_type = models.CharField(max_length=50, verbose_name="Тип ліжка")
    area = models.PositiveIntegerField(verbose_name="Площа (м²)")
    amenities = models.TextField(verbose_name="Зручності")
    base_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        verbose_name="Базова ціна за ніч"
    )
    images = models.JSONField(default=list, verbose_name="Фото (URLs)")
    is_active = models.BooleanField(default=True, verbose_name="Активний")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Номер"
        verbose_name_plural = "Номери"

    def __str__(self):
        return self.name


class Guest(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Гість"
        verbose_name_plural = "Гості"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Очікує підтвердження'),
        ('confirmed', 'Підтверджено'),
        ('cancelled', 'Скасовано'),
        ('completed', 'Завершено'),
    ]

    booking_code = models.CharField(max_length=20, unique=True, verbose_name="Код бронювання")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name="Номер")
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE, verbose_name="Гість")
    check_in = models.DateField(verbose_name="Дата заїзду")
    check_out = models.DateField(verbose_name="Дата виїзду")
    adults = models.PositiveIntegerField(verbose_name="Кількість дорослих")
    children = models.PositiveIntegerField(default=0, verbose_name="Кількість дітей")
    total_price = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        verbose_name="Загальна ціна"
    )
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending',
        verbose_name="Статус"
    )
    notes = models.TextField(blank=True, verbose_name="Примітки")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Бронювання"
        verbose_name_plural = "Бронювання"

    def __str__(self):
        return f"{self.booking_code} - {self.guest}"

    def save(self, *args, **kwargs):
        if not self.booking_code:
            self.booking_code = f"TB-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    @property
    def nights(self):
        return (self.check_out - self.check_in).days