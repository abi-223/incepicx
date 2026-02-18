from django.urls import path
from . import views  # Ensure views are properly imported

urlpatterns = [
    path('', views.home, name='home'),
    path('courses', views.courses, name='courses'),
    path('trainedcolleges', views.trainedcolleges, name='trainedcolleges'),
    path('registercourse', views.registercourse, name='registercourse'),
    path('aboutus', views.aboutus, name='aboutus'),
    path('newsroom', views.newsroom, name='newsroom'),
    path('letschat', views.letschat, name='letschat'),
    path('viewaccount', views.viewaccount, name='viewaccount'),
    path('completedprogrammes', views.completedprogrammes, name='completedprogrammes'), 
    path('payment', views.payment, name='payment'),  
    path('feedback', views.feedback, name='feedback'), 
    path('studentdashboard', views.studentdashboard, name='studentdashboard'),  
    path('certificate', views.certificate, name='certificate'),  
    path('syllabus', views.syllabus, name='syllabus'),  
]    
