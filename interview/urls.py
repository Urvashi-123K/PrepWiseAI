from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload-resume/', views.upload_resume, name='upload_resume'),
    path('questions/<int:resume_id>/', views.questions, name='questions'),
    path('upload-response/', views.upload_response, name='upload_response'),
    path('report/', views.report, name='report'),
]