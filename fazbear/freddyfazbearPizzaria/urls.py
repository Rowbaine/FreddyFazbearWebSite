"""
URL configuration for fazbear project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import include, path
from django.http import HttpResponse
from . import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('troubleshoot/', views.troubleshoot, name='troubleshoot'),
    path('animatronics/', views.animatronics, name='animatronics'),
    path('animatronics/<str:pk>/', views.animatronicsDetail, name='animatronicsDetail'),
    path('notes/', views.notes, name='notes'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path ('login_user/', views.login_user, name='login'),
    path('employee-monitoring/', views.employee_monitoring, name='employee_monitoring'),
    path('logout/', views.logout_user, name='logout'),
]
