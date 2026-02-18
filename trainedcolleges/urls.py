from django.urls import path
from . import views  # Ensure views are properly imported

urlpatterns = [
    path('', views.colleges, name='colleges'),  # Example path
]
