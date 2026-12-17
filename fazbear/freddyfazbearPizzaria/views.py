from django.shortcuts import render
from django.http import HttpResponse
from .models import *


def homepage(request):
    return render(request, 'freddyfazbearPizzaria/home.html')

def troubleshoot(request):
    return render(request, 'freddyfazbearPizzaria/troubleshoot.html')

def animatronics(request):
    return render(request, 'freddyfazbearPizzaria/animatronics.html')

def dashboard(request):
    return render(request, 'freddyfazbearPizzaria/dashboard.html')

def login(request):
    return render(request, 'freddyfazbearPizzaria/login.html')

def employee_monitoring(request):
    return render(request, 'freddyfazbearPizzaria/employee.html')