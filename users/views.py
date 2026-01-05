from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {"form":form})


def login_user(requset):
    if requset.method == "POST":
        form = AuthenticationForm(data=requset.POST)
        if form.is_valid():
            login(requset, form.get_user())
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(requset, 'users/login.html', {"form":form})
            
def logout_user(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")
    