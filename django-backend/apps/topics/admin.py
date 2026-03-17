from django.contrib import admin
from .models import Topic, CodeSnippet

class CodeSnippetInline(admin.TabularInline):
    model = CodeSnippet
    extra = 1

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'difficulty', 'order', 'created_at']
    list_filter = ['category', 'difficulty']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CodeSnippetInline]