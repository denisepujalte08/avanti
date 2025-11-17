from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, "index.html")

def pregunta(request):
    context = {}
    return render(request, "pregunta.html", context)

def login(request):
    if request.method == "POST":
        email = request.POST.get("email", default=None)
        password = request.POST.get("password", default=None)
    return render(request, 'login.html')
 
def register(request):
    return render(request, 'register.html')

#@login_required
def inicio_usuario(request):
    return render(request, "inicio.html")
