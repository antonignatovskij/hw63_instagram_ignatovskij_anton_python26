from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import QuerySet
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from insta_app.models import Publication
from insta_app.forms import PublicationCreateForm


class PublicationListView(ListView):
    model = Publication
    context_object_name = 'publications'
    template_name = 'insta_app/index.html'
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.is_authenticated:
            author_ids = self.request.user.subscriptions.values_list("subscription_id", flat=True)
            queryset = queryset.filter(author_id__in=author_ids)
        return queryset


class PublicationDetailView(DetailView):
    model = Publication
    context_object_name = 'publication'
    template_name = 'insta_app/pub_detail.html'

class PublicationCreateView(LoginRequiredMixin, CreateView):
    model = Publication
    form_class = PublicationCreateForm
    template_name = 'insta_app/pub_create.html'

    def form_valid(self, form):
        user = self.request.user
        form.instance.author = user
        user.publications_counter += 1
        user.save()
        return super().form_valid(form)


    def get_success_url(self):
        return reverse('insta_app:pub_detail', kwargs={'pk': self.object.pk})

class PublicationUpdateView(UserPassesTestMixin, UpdateView):
    model = Publication
    form_class = PublicationCreateForm
    template_name = 'insta_app/pub_update.html'

    def test_func(self):
        return self.request.user.is_authenticated and self.get_object().author == self.request.user

    def get_success_url(self):
        return reverse('insta_app:pub_detail', kwargs={'pk': self.object.pk})

class PublicationDeleteView(UserPassesTestMixin, DeleteView):
    model = Publication
    context_object_name = 'publication'
    template_name = 'insta_app/pub_delete.html'
    success_url = reverse_lazy('insta_app:pub_list')

    def test_func(self):
        return self.request.user.is_authenticated and self.get_object().author == self.request.user

    def form_valid(self, form):
        form = super().get_form()
        user = self.request.user
        user.publications_counter -= 1
        user.save()
        return super().form_valid(form)


