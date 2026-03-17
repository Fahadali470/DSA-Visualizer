from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .models import Topic
from .serializers import TopicListSerializer, TopicDetailSerializer

@api_view(['GET'])
@permission_classes([AllowAny])
def get_topics(request):
    topics = Topic.objects.all()
    category = request.query_params.get('category')
    difficulty = request.query_params.get('difficulty')
    
    if category:
        topics = topics.filter(category=category)
    if difficulty:
        topics = topics.filter(difficulty=difficulty)
    
    serializer = TopicListSerializer(topics, many=True, context={'request': request})
    return Response({
        'success': True,
        'data': serializer.data
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_topic_detail(request, topic_id):
    try:
        topic = Topic.objects.get(id=topic_id)
        serializer = TopicDetailSerializer(topic, context={'request': request})
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Topic.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Topic not found'
        }, status=status.HTTP_404_NOT_FOUND)