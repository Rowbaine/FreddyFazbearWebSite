from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from .models import Animatronic, Notes_message
## ------------------- CSRF Deactivate------------------- ##
from django.views.decorators.csrf import csrf_exempt

## ------------------- Login Required ------------------- ##
from django.contrib.auth.decorators import login_required

@login_required
def homepage(request):
    return render(request, 'freddyfazbearPizzaria/home.html')

@login_required
def troubleshoot(request):
    return render(request, 'freddyfazbearPizzaria/troubleshoot.html')

## ------------------- Animatronics ------------------- ##
@login_required
def animatronics(request):
    animatronics_list = Animatronic.objects.all()
    context = { 'animatronics': animatronics_list}
    return render(request, 'freddyfazbearPizzaria/animatronics.html',context)

@login_required
def animatronicsDetail(request,pk):
    target = Animatronic.objects.get(id=pk)
    return render(request, 'freddyfazbearPizzaria/animatronic_detail.html', {'animatronic': target})


@login_required
def dashboard(request):
    animatronics_list = Animatronic.objects.all()
    return render(request, 'freddyfazbearPizzaria/dashboard.html', {'animatronics': animatronics_list})

@login_required
def employee_monitoring(request):
    return render(request, 'freddyfazbearPizzaria/employee.html')

## ------------------- Notes ------------------- ##
@login_required
def notes(request):
    if request.method == "POST":
        message = request.POST.get("message", "").strip()
        if message:
            Notes_message.objects.create(user=request.user, message=message[:500])
        return redirect("notes")

    notes_list = Notes_message.objects.select_related("user").order_by("-created_at")
    return render(request, "freddyfazbearPizzaria/notes.html", {"notes": notes_list})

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

## ------------------- Logout ------------------- ##
@csrf_exempt
@login_required
def logout_user(request):
    if request.method == 'POST':
        logout(request)
    return redirect('login')

