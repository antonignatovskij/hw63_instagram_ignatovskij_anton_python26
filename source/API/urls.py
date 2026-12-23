from django.urls import include, path
from rest_framework import routers
from API.views import PublicationViewSet

router = routers.DefaultRouter()
router.register(r'publications', PublicationViewSet)

app_name = 'api_v1'
urlpatterns = [
    path('', include(router.urls)),
]