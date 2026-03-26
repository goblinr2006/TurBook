from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']
        
        if password == password2:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Имя пользователя уже существует')
            else:
                user = User.objects.create_user(username=username, password=password)
                login(request, user)
                messages.success(request, 'Регистрация успешна!')
                return redirect('tour_list')
        else:
            messages.error(request, 'Пароли не совпадают')
    
    return render(request, 'users/register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        
        if user:
            login(request, user)
            return redirect('tour_list')
        else:
            messages.error(request, 'Неверное имя или пароль')
    
    return render(request, 'users/login.html')

def logout_view(request):
    logout(request)
    return redirect('tour_list')