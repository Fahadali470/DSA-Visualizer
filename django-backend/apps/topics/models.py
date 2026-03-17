from django.db import models

class Topic(models.Model):
    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
    ]
    
    CATEGORY_CHOICES = [
        ('Sorting', 'Sorting'),
        ('Searching', 'Searching'),
        ('Linked Lists', 'Linked Lists'),
        ('Trees', 'Trees'),
        ('Graphs', 'Graphs'),
        ('Stack', 'Stack'),
        ('Queue', 'Queue'),
        ('Hashing', 'Hashing'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    description = models.TextField()
    algorithm_steps = models.JSONField(default=list)
    pseudocode = models.TextField()
    time_complexity = models.CharField(max_length=50)
    space_complexity = models.CharField(max_length=50)
    real_world_examples = models.JSONField(default=list)
    visualization_config = models.JSONField(default=dict)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'topics'
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title


class CodeSnippet(models.Model):
    LANGUAGE_CHOICES = [
        ('cpp', 'C++'),
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('java', 'Java'),
        ('c', 'C'),
    ]
    
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='code_snippets')
    language = models.CharField(max_length=20, choices=LANGUAGE_CHOICES)
    code = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'code_snippets'
        unique_together = ['topic', 'language']
    
    def __str__(self):
        return f"{self.topic.title} - {self.language}"