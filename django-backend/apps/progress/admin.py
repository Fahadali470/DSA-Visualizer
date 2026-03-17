from django.contrib import admin
from .models import Progress, TopicCompletion

@admin.register(Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'topic', 'activity_type', 'completed', 'created_at']
    list_filter = ['activity_type', 'completed', 'created_at']
    search_fields = ['user__username', 'topic__title']

@admin.register(TopicCompletion)
class TopicCompletionAdmin(admin.ModelAdmin):
    list_display = ['user', 'topic', 'completed_at']
    list_filter = ['completed_at']
    search_fields = ['user__username', 'topic__title']