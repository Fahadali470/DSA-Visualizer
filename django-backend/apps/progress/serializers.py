from rest_framework import serializers
from .models import Progress, TopicCompletion

class ProgressSerializer(serializers.ModelSerializer):
    topic_title = serializers.CharField(source='topic.title', read_only=True)
    
    class Meta:
        model = Progress
        fields = '__all__'


class TopicCompletionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TopicCompletion
        fields = '__all__'