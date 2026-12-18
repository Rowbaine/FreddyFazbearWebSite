from django.shortcuts import render
from django.http import HttpResponse
from .models import Animatronic


def homepage(request):
    return render(request, 'freddyfazbearPizzaria/home.html')

def troubleshoot(request):
    return render(request, 'freddyfazbearPizzaria/troubleshoot.html')

def animatronics(request):
    animatronics_list = Animatronic.objects.all()
    context = { 'animatronics': animatronics_list}
    return render(request, 'freddyfazbearPizzaria/animatronics.html',context)

def dashboard(request):
    return render(request, 'freddyfazbearPizzaria/dashboard.html')

def login(request):
    return render(request, 'freddyfazbearPizzaria/login.html')

def employee_monitoring(request):
    return render(request, 'freddyfazbearPizzaria/employee.html')