from django.contrib.auth import get_user_model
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


class Subscribe(models.Model):
    subscriber = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='subscriptions', verbose_name='Подписчик')
    subscription = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='subscribers', verbose_name='Подписка')

    class Meta:
        verbose_name = 'Подписка'
        verbose_name_plural = 'Подписки'
        constraints = [
            models.UniqueConstraint(
                fields=["subscriber", "subscription"],
                name="unique_subscription",
            ),
            models.CheckConstraint(
                condition=~models.Q(subscriber=models.F("subscription")),
                name="no_self_subscription",
            ),
        ]