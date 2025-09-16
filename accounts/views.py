from django.shortcuts import render, redirect


def signup_view(request):
    return render(request, 'accounts/signup.html')


def login_view(request):
    return render(request, 'accounts/login.html')


def logout_view(request):
    return redirect('home')  # We'll wire this up later with actual logout logic
