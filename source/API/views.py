from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from API.serializers import PublicationSerializer, CommentSerializer
from insta_app.models import Publication, Like, Comment


# Create your views here.

class PublicationViewSet(viewsets.ModelViewSet):
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def update(self, request, *args, **kwargs):
        if self.get_object().author_id != request.user.pk:
            raise PermissionDenied("Редактировать публикацию может только автор.")
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if self.get_object().author_id != request.user.pk:
            raise PermissionDenied("Удалить публикацию может только автор.")
        return super().destroy(request, *args, **kwargs)



class LikeApiView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, publication_id):
        publication = get_object_or_404(Publication, pk=publication_id)
        Like.objects.get_or_create(publication=publication, liker=request.user)
        publication.refresh_from_db(fields=['likes_counter'])
        return Response({'likes_counter': publication.likes_counter})

    def delete(self, request, publication_id):
        publication = get_object_or_404(Publication, pk=publication_id)
        Like.objects.filter(publication=publication, liker=request.user).delete()
        publication.refresh_from_db(fields=['likes_counter'])
        return Response({'likes_counter': publication.likes_counter})


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    def update(self, request, *args, **kwargs):
        if self.get_object().author_id != request.user.pk:
            raise PermissionDenied("Редактировать комментарий может только автор.")
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if self.get_object().author_id != request.user.pk:
            raise PermissionDenied("Удалить комментарий может только автор.")
        return super().destroy(request, *args, **kwargs)