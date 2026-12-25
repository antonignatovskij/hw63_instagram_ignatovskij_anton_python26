from django.urls import include, path
from rest_framework import routers
from API.views import PublicationViewSet, LikeApiView, CommentViewSet

router = routers.DefaultRouter()
router.register(r'publications', PublicationViewSet)
router.register(r'comments', CommentViewSet)

app_name = 'api_v1'
urlpatterns = [
    path('', include(router.urls)),
    path('publications/<int:publication_id>/like/', LikeApiView.as_view(), name='publication_like'),
]
