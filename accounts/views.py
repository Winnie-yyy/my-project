from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render,redirect

def home_view(request):
    return redirect('login')
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username','').strip()
        password = request.POST.get('password','')

        if not username or not password:
            messages.error(request,'用户名和密码不能为空')
        else:
            User.objects.create_user(username=username,password=password)
            messages.success(request,'注册成功！请登录')
            return redirect('login')
    return render(request,'accounts/register.html')
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username','').strip()
        password = request.POST.get('password','')
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            messages.error(request,'用户名或密码错误')
    return render(request,'accounts/login.html')
def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request,'accounts/dashboard.html')
def logout_view(request):
    logout(request)
    messages.info(request,'已退出登录')
    return redirect('login')

