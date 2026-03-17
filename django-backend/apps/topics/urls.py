from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_topics, name='get_topics'),
    path('<int:topic_id>', views.get_topic_detail, name='get_topic_detail'),
]