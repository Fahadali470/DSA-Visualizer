from django.urls import path
from . import views

urlpatterns = [
    path('save', views.save_progress, name='save_progress'),
    path('', views.get_progress, name='get_progress'),
]