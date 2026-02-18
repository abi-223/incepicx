from django.shortcuts import render
from django.http import HttpResponse
from homepage.models import UserInput

def home(request):
    return render(request,"home.html")

def courses(request):
    return render(request,"courses.html")

def trainedcolleges(request):
    return render(request,"trainedcolleges.html")

def registercourse(request):
    if request.method == 'POST':
        # if request.POST.get('name') and request.POST.get('email') and request.POST.get('phone') and request.POST.get('course') and request.POST.get('mode'):
            register = UserInput()
            register.name = request.POST.get('name')
            register.email = request.POST.get('email')
            register.phone = request.POST.get('phone')
            register.course = request.POST.get('course')
            register.mode = request.POST.get('mode')
            register.save()
    return render(request,"registercourse.html")

def aboutus(request):
    return render(request,"aboutus.html")

def newsroom(request):
    return render(request,"newsroom.html")

def letschat(request):
    return render(request,"letschat.html")

def viewaccount(request):
    return render(request,"viewaccount.html")

def completedprogrammes(request):
    return render(request,"completedprogrammes.html")

def payment(request):
    return render(request,"payment.html")

def feedback(request):
    return render(request,"feedback.html")

def studentdashboard(request):
    return render(request,"studentdashboard.html")

def certificate(request):
    return render(request,"certificate.html")

def syllabus(request):
    return render(request,"syllabus.html")







