from django.contrib.auth import get_user_model
from django.db import models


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