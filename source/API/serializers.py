from rest_framework import serializers

from insta_app.models import Publication, Like, Comment





class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author', 'text', 'created_at']
        read_only_fields = ['id', 'author', 'created_at']

class PublicationSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Publication
        fields = '__all__'
        read_only_fields = ['id', 'author', 'likes_counter', 'comments_counter', 'created_at']