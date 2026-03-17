from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from .engine_connector import execute_cpp_engine
from .validators import validate_visualization_input

@api_view(['POST'])
@permission_classes([AllowAny])
def visualize(request):
    # Validate input
    is_valid, error_message, validated_data = validate_visualization_input(request.data)
    
    if not is_valid:
        return Response({
            'success': False,
            'message': 'Invalid input',
            'errors': error_message
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Execute C++ engine
    success, result = execute_cpp_engine(validated_data)
    
    if not success:
        return Response({
            'success': False,
            'message': 'Engine execution failed',
            'error': result
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    return Response({
        'success': True,
        'data': result
    }, status=status.HTTP_200_OK)