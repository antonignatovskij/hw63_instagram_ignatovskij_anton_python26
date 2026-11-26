from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


class MyUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = UserCreationForm.Meta.fields + (
            'password1',
            'password2',
            'email',
            'avatar',
            'first_name',
            'last_name',
            'phone_number',
            'bio',
            'gender'
        )
