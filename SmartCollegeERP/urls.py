from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),

    # Home
    path(
        "",
        TemplateView.as_view(template_name="students/dashboard.html"),
        name="home"
    ),

    # Authentication
    path("login/", include("django.contrib.auth.urls")),

    # Apps
    path("students/", include("students.urls")),
    path("teachers/", include("teachers.urls")),
    path("departments/", include("departments.urls")),
    path("courses/", include("courses.urls")),
    path("attendance/", include("attendance.urls")),
    path("fees/", include("fees.urls")),
    path("results/", include("results.urls")),

    # Chatbot
    path("chatbot/", include("chatbot.urls")),
]