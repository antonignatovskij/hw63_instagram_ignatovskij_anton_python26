from django.contrib import admin
from django.contrib.admin import ModelAdmin
from django.contrib.auth import get_user_model

# Register your models here.


User = get_user_model()

@admin.register(User)
class CustomUserAdmin(ModelAdmin):
    list_display = ('username', 'email', 'bio', 'phone_number', 'gender')
    readonly_fields = ('publications_counter', 'subscriptions_counter', 'subscribers_counter')


