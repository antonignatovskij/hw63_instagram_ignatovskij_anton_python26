from django.conf import settings
from django.db import models
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from insta_app.models.publication import Publication


class Comment(models.Model):
    publication = models.ForeignKey(
        "Publication", on_delete=models.CASCADE, related_name="comments",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="publication_comments",
    )
    text = models.TextField("Комментарий", max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("created_at", "pk")
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"


@receiver(post_save, sender=Comment)
def increment_comments_counter(sender, instance, created, raw, using, **kwargs):
    if created and not raw:
        Publication.objects.using(using).filter(pk=instance.publication_id).update(
            comments_counter=models.F("comments_counter") + 1,
        )


@receiver(post_delete, sender=Comment)
def decrement_comments_counter(sender, instance, using, **kwargs):
    Publication.objects.using(using).filter(pk=instance.publication_id).update(
        comments_counter=models.F("comments_counter") - 1,
    )
