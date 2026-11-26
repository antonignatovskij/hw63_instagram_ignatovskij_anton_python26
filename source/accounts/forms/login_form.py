from django import forms
from django.contrib.auth import get_user_model


class LoginForm(forms.Form):
    identifier = forms.CharField(max_length=300, required=True, label='Введите юзернейм или email:')
    password = forms.CharField(max_length=300, required=True, label='пароль', widget=forms.PasswordInput)