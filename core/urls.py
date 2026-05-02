from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls), # Default Django Admin
    path('accounts/', include('accounts.urls')),
    path('accounts/', include('django.contrib.auth.urls')), # Handles Login/Logout/Reset
    path('', include('tasks.urls')),
]