from django.contrib.auth import get_user_model
from django.db import models
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from insta_app.models.publication import Publication


class Like(models.Model):
    liker = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name="publication_likes",
        verbose_name="Кто лайкнул",
    )
    publication = models.ForeignKey(
        "Publication",
        on_delete=models.CASCADE,
        related_name="likes",
        verbose_name="Публикация",
    )

    class Meta:
        verbose_name = "Лайк"
        verbose_name_plural = "Лайки"
        constraints = [
            models.UniqueConstraint(
                fields=["liker", "publication"],
                name="unique_publication_like",
            ),
        ]


@receiver(post_save, sender=Like)
def increment_likes_counter(sender, instance, created, raw, using, **kwargs):
    if created and not raw:
        Publication.objects.using(using).filter(pk=instance.publication_id).update(
            likes_counter=models.F("likes_counter") + 1,
        )


@receiver(post_delete, sender=Like)
def decrement_likes_counter(sender, instance, using, **kwargs):
    Publication.objects.using(using).filter(pk=instance.publication_id).update(
        likes_counter=models.F("likes_counter") - 1,
    )
