from django.urls import path

from main import views
from . import ai_views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('ai-chat/', ai_views.ai_chat, name='ai_chat'),
    path('ai-test/', views.ai_test_page)
]
