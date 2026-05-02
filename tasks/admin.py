from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'assigned_to', 'status', 'is_deleted')
    list_filter = ('status', 'is_deleted')
    search_fields = ('title', 'description')