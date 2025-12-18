from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('regno')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})

    return render(request, 'accounts/login.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('regno')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/signup.html', {'error': 'User already exists'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('/login/')

    return render(request, 'accounts/signup.html')


@login_required(login_url='/login/')
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')


@login_required(login_url='/login/')
def profile_view(request):
    return render(request, 'accounts/profile.html')


@login_required(login_url='/login/')
def courses_view(request):
    return render(request, 'accounts/courses.html')


@login_required(login_url='/login/')
def notices_view(request):
    return render(request, 'accounts/notices.html')


@login_required(login_url='/login/')
def results_view(request):
    return render(request, 'accounts/results.html')
def logout_view(request):
    logout(request)
    return redirect('/login/')

