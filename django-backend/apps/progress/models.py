from django.db import models
from apps.users.models import User
from apps.topics.models import Topic

class Progress(models.Model):
    ACTIVITY_TYPES = [
        ('visualization', 'Visualization'),
        ('quiz', 'Quiz'),
        ('topic_view', 'Topic View'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    metadata = models.JSONField(default=dict)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'progress'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.topic.title} - {self.activity_type}"


class TopicCompletion(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='completions')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='completions')
    completed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'topic_completions'
        unique_together = ['user', 'topic']
    
    def __str__(self):
        return f"{self.user.username} - {self.topic.title}"