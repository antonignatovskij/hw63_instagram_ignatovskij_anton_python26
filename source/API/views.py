from rest_framework import viewsets

from API.serializers import PublicationSerializer
from insta_app.models import Publication


# Create your views here.

class PublicationViewSet(viewsets.ModelViewSet):
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer