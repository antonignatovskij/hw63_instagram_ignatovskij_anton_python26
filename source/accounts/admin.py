from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin
from accounts.models import Subscribe


# Register your models here.


User = get_user_model()

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'bio', 'phone_number', 'gender')
    readonly_fields = ('publications_counter', 'subscriptions_counter', 'subscribers_counter')

    fieldsets = UserAdmin.fieldsets + (
        ("Профиль", {"fields": ("avatar", "bio", "phone_number", "gender")}),
        ("Счётчики", {"fields": readonly_fields}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Обязательные данные", {"fields": ("email", "avatar")}),
    )

admin.site.register(Subscribe)


