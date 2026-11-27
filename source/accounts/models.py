from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
GENDER_CHOICES = {
        "М": "Мужчина",
        "Ж": "Женщина",
    }

class User(AbstractUser):
    email = models.EmailField(max_length=255, unique=True, null=False, blank=False, verbose_name='Электронная почта')
    avatar = models.ImageField(null=False, blank=False, upload_to='user_pics', verbose_name='Аватар')
    bio = models.CharField(max_length=500, blank=True, null=True, verbose_name='Описание')
    phone_number = models.CharField(max_length=255, null=True, blank=True, verbose_name='Номер телефона')
    gender = models.CharField(null=True, blank=True, choices=GENDER_CHOICES, verbose_name='Пол')
    publications_counter = models.IntegerField(null=False, default=0)
    subscriptions_counter = models.IntegerField(null=False, default=0)
    subscribers_counter = models.IntegerField(null=False, default=0)

    def __str__(self):
        return f'{self.pk}: Профиль пользователя {self.username[:30]}'

    class Meta:
        verbose_name = 'Профиль'
        verbose_name_plural = 'Профили'