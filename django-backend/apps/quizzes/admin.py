from django.contrib import admin
from .models import Quiz, Question, QuizAttempt

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'topic', 'created_at']
    list_filter = ['topic']
    search_fields = ['title', 'description']
    inlines = [QuestionInline]

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'score', 'attempted_at']
    list_filter = ['quiz', 'attempted_at']
    search_fields = ['user__username', 'quiz__title']