from django.contrib.auth import get_user_model, login, authenticate
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView, UpdateView, DetailView, ListView

from accounts.forms import LoginForm, UserUpdateForm, MyUserCreationForm, SimpleSearchForm
from main import settings
from accounts.models import Subscribe, User


# Create your views here.

class UserSearchResultsView(ListView):
    model = get_user_model()
    template_name = 'accounts/search_results.html'
    context_object_name = 'users'

    def get_queryset(self):
        queryset = super().get_queryset()
        if not self.search_value:
            return queryset.none()
        return queryset.filter(
            Q(username__icontains=self.search_value)
            | Q(email__icontains=self.search_value)
            | Q(first_name__icontains=self.search_value)
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        context['form'] = self.form
        context['search'] = self.search_value
        return context

    def get(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().get(request, *args, **kwargs)

    def get_search_form(self):
        return SimpleSearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']
        return None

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
        self.object = form.save()
        login(self.request, self.object)
        return redirect(self.get_success_url())

    def get_success_url(self):
        next_url = self.request.GET.get('next')
        if not next_url:
            next_url = self.request.POST.get('next')
        if not next_url:
            next_url = reverse('accounts:profile', kwargs={'pk': self.object.pk})
        return next_url

class UserDetailView(LoginRequiredMixin, DetailView):
    model = get_user_model()
    template_name = 'accounts/profile.html'
    context_object_name = 'user'

    def get_object(self, queryset=None):
        user = super().get_object(queryset)
        user.publications_counter = user.publications.count()
        user.save(update_fields=['publications_counter'])
        return user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publications'] = self.object.publications.with_like_state(self.request.user).order_by('-created_at')
        context["is_following"] = self.object.subscribers.filter(subscriber=self.request.user,).exists()
        return context

    def post(self, request, *args, **kwargs):
        subscriber = request.user
        target = self.get_object()
        action = request.POST.get("sbcr_type")

        if subscriber != target:
            pair = {"subscriber": subscriber, "subscription": target}
            delta = 0

            if action == "+":
                _, created = Subscribe.objects.get_or_create(**pair)
                if created:
                    delta = 1
            elif action == "-":
                deleted, _ = Subscribe.objects.filter(**pair).delete()
                if deleted:
                    delta = -1

            if delta:
                subscriber.subscriptions_counter += delta
                target.subscribers_counter += delta
                subscriber.save(update_fields=["subscriptions_counter"])
                target.save(update_fields=["subscribers_counter"])

        return redirect("accounts:profile", pk=target.pk)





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



