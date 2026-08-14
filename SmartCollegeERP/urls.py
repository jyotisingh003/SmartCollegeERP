from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView


urlpatterns = [

    # =========================
    # ADMIN
    # =========================

    path(
        "admin/",
        admin.site.urls
    ),


    # =========================
    # WELCOME / HOME SCREEN
    # =========================

    path(
        "",
        TemplateView.as_view(
            template_name="home/welcome.html"
        ),
        name="home"
    ),


    # =========================
    # ERP DASHBOARD
    # =========================

    path(
        "dashboard/",
        TemplateView.as_view(
            template_name="students/dashboard.html"
        ),
        name="dashboard"
    ),


    # =========================
    # AUTHENTICATION
    # =========================

    path(
        "login/",
        include("django.contrib.auth.urls")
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