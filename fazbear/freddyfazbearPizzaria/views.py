from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from .models import Animatronic
## ------------------- CSRF ------------------- ##
from django.views.decorators.csrf import csrf_exempt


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

## ------------------- Login ------------------- ##
@csrf_exempt
def login_user(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            return redirect('login')
    else:
        return render(request, 'freddyfazbearPizzaria/login.html')

def employee_monitoring(request):
    return render(request, 'freddyfazbearPizzaria/employee.html')
