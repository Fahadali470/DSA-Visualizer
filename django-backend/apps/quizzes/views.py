from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from .models import Quiz, Question, QuizAttempt
from .serializers import QuizSerializer, QuizAttemptSerializer
from apps.topics.models import Topic

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_quiz(request, topic_id):
    try:
        topic = Topic.objects.get(id=topic_id)
        quiz = Quiz.objects.filter(topic=topic).first()
        
        if not quiz:
            return Response({
                'success': False,
                'message': 'No quiz available for this topic'
            }, status=status.HTTP_404_NOT_FOUND)
        
        questions = quiz.questions.all()
        questions_data = []
        
        for question in questions:
            q_data = {
                'id': question.id,
                'question': question.question_text,
                'type': question.question_type,
                'options': question.options,
            }
            questions_data.append(q_data)
        
        return Response({
            'success': True,
            'data': {
                'topic_id': topic.id,
                'topic_title': topic.title,
                'quiz_id': quiz.id,
                'quiz_title': quiz.title,
                'questions': questions_data
            }
        }, status=status.HTTP_200_OK)
    
    except Topic.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Topic not found'
        }, status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_quiz(request, topic_id):
    try:
        topic = Topic.objects.get(id=topic_id)
        quiz = Quiz.objects.filter(topic=topic).first()
        
        if not quiz:
            return Response({
                'success': False,
                'message': 'No quiz available for this topic'
            }, status=status.HTTP_404_NOT_FOUND)
        
        answers = request.data.get('answers', [])
        questions = quiz.questions.all()
        
        correct_count = 0
        results = []
        
        for answer in answers:
            question_id = answer.get('question_id')
            user_answer = answer.get('answer')
            
            try:
                question = questions.get(id=question_id)
                is_correct = str(user_answer) == str(question.correct_answer)
                
                if is_correct:
                    correct_count += 1
                
                results.append({
                    'question_id': question_id,
                    'is_correct': is_correct,
                    'user_answer': user_answer,
                    'correct_answer': question.correct_answer,
                    'explanation': question.explanation
                })
            except Question.DoesNotExist:
                continue
        
        total_questions = len(questions)
        score = (correct_count / total_questions * 100) if total_questions > 0 else 0
        
        # Save quiz attempt
        QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            total_questions=total_questions,
            correct_answers=correct_count,
            answers=answers
        )
        
        return Response({
            'success': True,
            'data': {
                'score': score,
                'total_questions': total_questions,
                'correct_answers': correct_count,
                'results': results
            }
        }, status=status.HTTP_200_OK)
    
    except Topic.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Topic not found'
        }, status=status.HTTP_404_NOT_FOUND)