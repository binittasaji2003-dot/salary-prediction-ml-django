from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .salary_model import model as slr_model
from .salary_prediction_mlr import model as mlr_model
from .salary_prediction_pr import model as pr_model, poly



def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists"})

        User.objects.create_user(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name
        )

        return redirect('login')

    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- PAGES ---------------- #

@login_required
def home(request):
    return render(request, "home.html")


@login_required
def slr_predict(request):
    prediction = None

    if request.method == "POST":
        experience = float(request.POST.get("experience"))
        result = slr_model.predict([[experience]])
        prediction = round(result[0][0], 2)

    return render(request, "slr.html", {"prediction": prediction})


@login_required
def mlr_predict(request):
    prediction = None

    if request.method == "POST":
        experience = float(request.POST.get("experience"))
        education = float(request.POST.get("education"))

        result = mlr_model.predict([[experience, education]])
        prediction = round(result[0][0], 2)

    return render(request, "mlr.html", {"prediction": prediction})

@login_required
def pr_predict(request):
    prediction = None

    if request.method == "POST":
        experience = float(request.POST.get("experience"))

        X = poly.transform([[experience]])
        result = pr_model.predict(X)

        prediction = round(result[0][0],2)

    return render(request,"pr.html",{"prediction":prediction})