from django.urls import path
from . import views

urlpatterns = [
    path('<int:topic_id>', views.get_quiz, name='get_quiz'),
    path('<int:topic_id>/submit', views.submit_quiz, name='submit_quiz'),
]