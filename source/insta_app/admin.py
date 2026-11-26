from django.contrib import admin
from insta_app.models import Publication


# Register your models here.

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    fields = ('id', 'description', 'picture', 'author', 'created_at', 'likes_counter', 'comments_counter')
    readonly_fields = ('id', 'created_at', 'likes_counter', 'comments_counter')