from rest_framework import serializers

from insta_app.models import Publication


class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = '__all__'
        read_only_fields = ['id', 'author', 'likes_counter', 'comments_counter', 'created_at']