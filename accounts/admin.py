from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Add is_archived to the admin list view
    list_display = ('username', 'email', 'is_staff', 'is_archived')
    
    # Add is_archived to the user edit page
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('is_archived',)}),
    )