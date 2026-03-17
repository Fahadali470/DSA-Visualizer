from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Progress, TopicCompletion
from .serializers import ProgressSerializer
from apps.topics.models import Topic

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def save_progress(request):
    try:
        topic_id = request.data.get('topic_id')
        activity_type = request.data.get('activity_type')
        metadata = request.data.get('metadata', {})
        completed = request.data.get('completed', False)
        
        if not topic_id or not activity_type:
            return Response({
                'success': False,
                'message': 'topic_id and activity_type are required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        topic = Topic.objects.get(id=topic_id)
        
        progress = Progress.objects.create(
            user=request.user,
            topic=topic,
            activity_type=activity_type,
            metadata=metadata,
            completed=completed
        )
        
        # Mark topic as completed if specified
        if completed:
            TopicCompletion.objects.get_or_create(
                user=request.user,
                topic=topic
            )
        
        return Response({
            'success': True,
            'message': 'Progress saved successfully',
            'data': {
                'progress_id': progress.id,
                'topic_id': topic.id,
                'user_id': request.user.id,
                'activity_type': activity_type,
                'timestamp': progress.created_at.isoformat()
            }
        }, status=status.HTTP_200_OK)
    
    except Topic.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Topic not found'
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_progress(request):
    try:
        # Get user's progress
        total_topics = Topic.objects.count()
        completed_topics = TopicCompletion.objects.filter(user=request.user).count()
        completion_percentage = (completed_topics / total_topics * 100) if total_topics > 0 else 0
        
        # Get quiz attempts count
        quizzes_completed = request.user.quiz_attempts.count()
        
        # Get visualization attempts count
        visualizations_attempted = Progress.objects.filter(
            user=request.user,
            activity_type='visualization'
        ).count()
        
        # Get recent activity
        recent_progress = Progress.objects.filter(user=request.user)[:10]
        recent_activity = []
        
        for progress in recent_progress:
            recent_activity.append({
                'topic_id': progress.topic.id,
                'topic_title': progress.topic.title,
                'activity_type': progress.activity_type,
                'timestamp': progress.created_at.isoformat()
            })
        
        return Response({
            'success': True,
            'data': {
                'user_id': request.user.id,
                'username': request.user.username,
                'total_topics': total_topics,
                'completed_topics': completed_topics,
                'completion_percentage': round(completion_percentage, 2),
                'quizzes_completed': quizzes_completed,
                'visualizations_attempted': visualizations_attempted,
                'recent_activity': recent_activity
            }
        }, status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({
            'success': False,
            'message': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)