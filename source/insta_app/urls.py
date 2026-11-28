from django.urls import path
from insta_app.views import (
    PublicationCreateView,
    PublicationDeleteView,
    PublicationDetailView,
    PublicationLikeView,
    PublicationListView,
    PublicationUpdateView,
)


app_name = 'insta_app'

urlpatterns = [
    path('', PublicationListView.as_view(), name='home'),
    path('publications/', PublicationListView.as_view(), name='pub_list'),
    path('create/', PublicationCreateView.as_view(), name='pub_create'),
    path('<int:pk>/detail/', PublicationDetailView.as_view(), name='pub_detail'),
    path('<int:pk>/update/', PublicationUpdateView.as_view(), name='pub_update'),
    path('<int:pk>/delete/', PublicationDeleteView.as_view(), name='pub_delete'),
    path('<int:pk>/like/', PublicationLikeView.as_view(), name='pub_like'),
]
