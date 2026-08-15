from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [

    # =========================
    # ADMIN
    # =========================

    path("admin/", admin.site.urls),


    # =========================
    # DASHBOARD
    # =========================

    path("", views.dashboard, name="dashboard"),


    # =========================
    # LOGIN
    # =========================

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login"
    ),


    # =========================
    # LOGOUT
    # =========================

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),


    # =========================
    # STUDENTS
    # =========================

    path(
        "students/",
        include("students.urls")
    ),


    # =========================
    # TEACHERS
    # =========================

    path(
        "teachers/",
        include("teachers.urls")
    ),


    # =========================
    # DEPARTMENTS
    # =========================

    path(
        "departments/",
        include("departments.urls")
    ),


    # =========================
    # COURSES
    # =========================

    path(
        "courses/",
        include("courses.urls")
    ),


    # =========================
    # ATTENDANCE
    # =========================

    path(
        "attendance/",
        include("attendance.urls")
    ),


    # =========================
    # FEES
    # =========================

    path(
        "fees/",
        include("fees.urls")
    ),


    # =========================
    # RESULTS
    # =========================

    path(
        "results/",
        include("results.urls")
    ),


    # =========================
    # AI CHATBOT
    # =========================

    path(
        "chatbot/",
        include("chatbot.urls")
    ),

]