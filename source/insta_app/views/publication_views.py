from django.contrib.auth.base_user import AbstractBaseUser
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import redirect_to_login
from django.db import transaction
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from insta_app.models import Publication, Like
from insta_app.forms import CommentForm, PublicationCreateForm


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
        return queryset.with_like_state(self.request.user)


class PublicationDetailView(DetailView):
    model = Publication
    context_object_name = 'publication'
    template_name = 'insta_app/pub_detail.html'

    def get_queryset(self):
        return super().get_queryset().with_like_state(self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = self.object.comments.select_related("author")
        if self.request.user.is_authenticated:
            context.setdefault("comment_form", CommentForm())
        return context

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())

        self.object = self.get_object()
        form = CommentForm(request.POST)
        if not form.is_valid():
            return self.render_to_response(self.get_context_data(comment_form=form), status=400)

        with transaction.atomic():
            form.instance.publication = self.object
            form.instance.author = request.user
            form.save()

        next_url = request.POST.get("next")
        if url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(next_url)
        return redirect("insta_app:pub_detail", pk=self.object.pk)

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


class PublicationLikeView(LoginRequiredMixin, View):
    def post(self, request, pk):
        publication = get_object_or_404(Publication, pk=pk)
        action = request.POST.get("action")

        if action == "like":
            _, created = Like.objects.get_or_create(liker=request.user, publication=publication)
            if created:
                Publication.objects.filter(pk=pk).update(likes_counter=F("likes_counter") + 1)
        elif action == "dislike":
            deleted, _ = Like.objects.filter(liker=request.user, publication=publication).delete()
            if deleted:
                Publication.objects.filter(pk=pk).update(likes_counter=F("likes_counter") - 1)

        next_url = request.POST.get("next")
        if url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
        ):
            return redirect(next_url)
        return redirect("insta_app:pub_detail", pk=pk)


