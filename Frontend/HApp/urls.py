from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctors_view, name='doctors'),
  path("doctor/<int:id>/", views.doctor_details, name="doctor_details"),

    path('appointment/', views.appointment_form, name='appointment'),
    path('appointment-success/', views.appointment_success, name='appointment_success'),
    path('departments/', views.departments, name='departments'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('payment/', views.payment, name="payment"),
   
    path('payment/', views.payment, name="payment"),
    path("signup/", views.register_view, name="signup"),

    



]
