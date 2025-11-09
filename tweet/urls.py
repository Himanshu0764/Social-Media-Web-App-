from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'tweet'

urlpatterns = [
    path('', views.index, name='index'),
    path('tweet/<int:tweet_id>/', views.detail, name='detail'),
    path('create/', views.create_tweet, name='create'),
    path('tweet/<int:tweet_id>/edit/', views.edit_tweet, name='edit'),
    path('tweet/<int:tweet_id>/delete/', views.delete_tweet, name='delete'),

    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='tweet/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
