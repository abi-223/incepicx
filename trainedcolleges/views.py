from django.shortcuts import render
from django.http import HttpResponse

def colleges(request):
    return render(request,"colleges.html")