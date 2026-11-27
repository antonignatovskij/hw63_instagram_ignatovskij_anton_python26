from django.contrib.auth.views import LogoutView
from django.urls import path
from accounts.views import login_view, RegisterView, UserDetailView, UserUpdateView, UserSearchResultsView


app_name = 'accounts'

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
    path('<int:pk>/', UserDetailView.as_view(), name='profile'),
    path('<int:pk>/update/', UserUpdateView.as_view(), name='update'),
    path('search_results/', UserSearchResultsView.as_view(), name='search_results'),
]
