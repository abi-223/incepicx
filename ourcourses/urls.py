from django.urls import path
from . import views  # Ensure views are properly imported

urlpatterns = [
    path('courses', views.courses, name='courses'),  # Example path
]
