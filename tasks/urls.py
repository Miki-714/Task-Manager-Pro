from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Dashboard (Home)
    path('', views.dashboard, name='dashboard'),
    
    # Task Directory (Full List)
    path('tasks/', views.task_list, name='task_list'),
    
    # Individual Task Actions
    path('task/create/', views.task_create_or_edit, name='task_create'),
    path('task/edit/<int:pk>/', views.task_create_or_edit, name='task_edit'),
    path('task/delete/<int:pk>/', views.soft_delete_task, name='soft_delete_task'),
    path('task/update-progress/<int:pk>/', views.update_progress, name='update_progress'),
    
    # User Management
    path('user/archive/<int:pk>/', views.archive_user, name='archive_user'),
    # Archive Hub
    path('archive/', views.archive_list, name='archive_list'),
    
    # Task Recovery/Cleanup
    path('task/restore/<int:pk>/', views.restore_task, name='restore_task'),
    path('task/delete-permanent/<int:pk>/', views.permanent_delete_task, name='permanent_delete_task'),
    
    # User Recovery/Cleanup
    path('user/restore/<int:pk>/', views.restore_user, name='restore_user'),
    path('user/delete-permanent/<int:pk>/', views.permanent_delete_user, name='permanent_delete_user'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    # Password Reset Paths
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(template_name='registration/password_reset.html'),
         name='password_reset'),
    
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'),
         name='password_reset_done'),
    
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'),
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'),
         name='password_reset_complete'),
]