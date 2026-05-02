from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('profile/', views.edit_profile, name='edit_profile'),
    path('users/', views.user_list, name='user_list'),
]