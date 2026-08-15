from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

from . import views


urlpatterns = [

    # Admin
    path("admin/", admin.site.urls),

    # Home / Dashboard
    path("", views.dashboard, name="dashboard"),

    # Login
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login"
    ),

    # Logout
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

    # Apps
    path("students/", include("students.urls")),
    path("teachers/", include("teachers.urls")),
    path("departments/", include("departments.urls")),
    path("courses/", include("courses.urls")),
    path("attendance/", include("attendance.urls")),
    path("fees/", include("fees.urls")),
    path("results/", include("results.urls")),

]