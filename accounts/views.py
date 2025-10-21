from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserForm
from .models import CustomUser

def login_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        password = request.POST.get("password")

        user = authenticate(request, phone=phone, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Tizimga muvaffaqiyatli kirdingiz!")
            return redirect("/")
        else:
            messages.error(request, "❌ Telefon yoki parol noto'g'ri!")
            return render(request, "accounts/auth.html")

    return render(request, "accounts/auth.html")


def logout_view(request):
    logout(request)
    return redirect("auth:login")


def register_view(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        
        if form.is_valid():
            phone = form.cleaned_data.get("phone")
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")

            CustomUser.objects.create_user(
                phone=phone,
                email=email,
                password=password
            )
            return redirect("auth:login")
        else:
            # Forma xato bo‘lsa ham, sahifani qayta ko‘rsatish kerak
            return render(request, "accounts/auth.html", {"form": form})
    
    else:
        form = UserForm()
        return render(request, "accounts/auth.html", {"form": form})
