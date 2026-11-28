from django.contrib.auth import get_user_model
from django.db import models

# Create your models here.

class PublicationQuerySet(models.QuerySet):
    def with_like_state(self, user):
        if not user.is_authenticated:
            return self
        likes = user.publication_likes.filter(publication_id=models.OuterRef("pk"))
        return self.annotate(is_liked=models.Exists(likes))


class Publication(models.Model):
    objects = PublicationQuerySet.as_manager()

    picture = models.ImageField(null=False, blank=False, upload_to='pub_pics', verbose_name='Картинка')
    description = models.CharField(max_length=500, null=False, blank=False, verbose_name="Описание")
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, null=False, blank=False, related_name='publications')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    likes_counter = models.IntegerField(default=0, null=False, verbose_name='Счетчик лайков')
    comments_counter = models.IntegerField(default=0, null=False, verbose_name='Счетчик комментариев')

    def __str__(self):
        return f'Публикация {self.pk}: {self.description[:40]}'

    class Meta:
        verbose_name = 'Публикация'
        verbose_name_plural = 'публикации'
