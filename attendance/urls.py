
from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path(
        "",
        views.attendance_dashboard,
        name="attendance_dashboard"
    ),

    # Attendance List
    path(
        "list/",
        views.attendance_list,
        name="attendance_list"
    ),

    # Add Attendance
    path(
        "add/",
        views.attendance_add,
        name="attendance_add"
    ),

    # Edit Attendance
    path(
        "edit/<int:id>/",
        views.attendance_edit,
        name="attendance_edit"
    ),

    # Delete Attendance
    path(
        "delete/<int:id>/",
        views.attendance_delete,
        name="attendance_delete"
    ),

]
