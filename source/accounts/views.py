from django.contrib.auth import get_user_model, login, authenticate
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.generic import CreateView, UpdateView, DetailView

from accounts.forms import LoginForm, UserUpdateForm, MyUserCreationForm
from main import settings


# Create your views here.

class RegisterView(CreateView):
    model = get_user_model()
    form_class = MyUserCreationForm
    template_name = 'accounts/register.html'

    def get_form_kwargs(self):
        form_kwargs = super().get_form_kwargs()
        if self.request.method == 'POST':
            form_kwargs['files'] = self.request.FILES
        return form_kwargs

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        if not next_url:
            next_url = self.request.POST.get('next')
        if not next_url:
            next_url = reverse('accounts:profile')
        return next_url

class UserDetailView(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'accounts/profile.html'
    context_object_name = 'user'


class UserUpdateView(UserPassesTestMixin, UpdateView):
    model = get_user_model()
    form_class = UserUpdateForm
    template_name = 'accounts/update.html'

    def test_func(self):
        return self.request.user.is_authenticated and self.get_object() == self.request.user

    def get_success_url(self):
        return reverse('accounts:profile', kwargs = {'pk': self.object.pk})

def login_view(request):
    context = {}
    if request.method == 'GET':
        context['form'] = LoginForm()
        return render(request, 'accounts/login.html', context)
    else:
        form = LoginForm(request.POST)
        if not form.is_valid():
            return render(request, 'accounts/login.html', {'form': form})

        identifier = form.cleaned_data["identifier"]
        password = form.cleaned_data["password"]

        user = authenticate(request, username=identifier, password=password)

        if user is None:
            account = get_user_model().objects.filter(email=identifier).first()
            if account is not None:
                user = authenticate(request, username=account.username, password=password)

        if user is not None:
            login(request, user)
            return redirect(settings.LOGIN_REDIRECT_URL)

        form.add_error(None, "Пользователь не найден или пароль неверный.")
        return render(request, 'accounts/login.html', {'form': form})



