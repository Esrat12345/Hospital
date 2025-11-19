from django.shortcuts import render, get_object_or_404, redirect
from .models import Doctor

def home(request):
    return render(request, "HApp/home.html")

def doctors_view(request):
    doctors = Doctor.objects.all()
    return render(request, "HApp/doctors.html", {"doctors": doctors})

def doctor_details(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    return render(request, "HApp/doctor_details.html", {"doctor": doctor})

def appointment_form(request):
    """
    Form view: shows the form and saves appointment info to session on POST,
    then redirects to 'payment' page.
    """
    doctors = Doctor.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        date = request.POST.get("date")
        doctor = request.POST.get("doctor")
        time = request.POST.get("time")  # here we store the doctor's name (as sent by the form)

        # Save in Django session for payment page
        request.session["appointment"] = {
            "name": name,
            "phone": phone,
            "date": date,
            "doctor": doctor,
             "time": time ,
        }

        return redirect("payment")   # <-- Redirect to payment page

    return render(request, "HApp/appointment_form.html", {"doctors": doctors})


def appointment_success(request):
    return render(request, "HApp/appointment_success.html")

def departments(request):
    return render(request, "HApp/departments.html")

from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.models import User

def login_view(request):
    if request.method == "POST":
        identifier = request.POST.get("identifier")
        password = request.POST.get("password")

        # Allow login using EITHER username or email
        try:
            user_obj = User.objects.get(Q(username=identifier) | Q(email=identifier))
            username = user_obj.username
        except User.DoesNotExist:
            messages.error(request, "Invalid username or email")
            return render(request, "HApp/login.html")

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Redirect to next page if available
            next_page = request.POST.get("next") or "home"
            return redirect(next_page)

        else:
            messages.error(request, "Incorrect password")
            return render(request, "HApp/login.html")

    return render(request, "HApp/login.html")


from django.contrib.auth.models import User
from django.contrib import messages

def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, "HApp/register.html")

        # Check if email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, "HApp/register.html")

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully! You can now log in.")
        return redirect("login")  # send user to login page after signup

    return render(request, "HApp/register.html")



def payment(request):
    """
    Read appointment from session and pass each value as a top-level template variable
    so payment.html can use {{ name }}, {{ doctor }}, {{ date }}, {{ phone }}.
    """
    data = request.session.get("appointment", {})

    context = {
        "name": data.get("name", ""),
        "phone": data.get("phone", ""),
        "date": data.get("date", ""),
        "doctor": data.get("doctor", ""),
        "time": data.get("time", ""),

    }

    return render(request, "HApp/payment.html", context)
