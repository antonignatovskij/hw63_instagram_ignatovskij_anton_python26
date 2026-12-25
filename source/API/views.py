from http.client import HTTPException

from rest_framework import viewsets, status
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from API.serializers import PublicationSerializer
from insta_app.models import Publication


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

