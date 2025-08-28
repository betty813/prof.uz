from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Profile


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2=request.POST.get("password2")

        region = request.POST.get("region")
        district = request.POST.get("district")
        school = request.POST.get("school")
        grade = request.POST.get("grade")
        grade_code = request.POST.get("grade_code")

        if User.objects.filter(username=username).exists():
            return redirect("register")
        
        if password!=password2:
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user,
            region=region,
            district=district,
            school=school,
            grade=grade,
            grade_code=grade_code
        )
        return redirect("login")

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home") 
        
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")
