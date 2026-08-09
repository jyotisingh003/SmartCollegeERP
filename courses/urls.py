from django.urls import path
from . import views


urlpatterns = [

    # Course List
    path(
        "",
        views.course_list,
        name="course_list"
    ),


    # Add Course
    path(
        "add/",
        views.course_add,
        name="course_add"
    ),


    # Edit Course
    path(
        "edit/<int:id>/",
        views.course_edit,
        name="course_edit"
    ),


    # Delete Course
    path(
        "delete/<int:id>/",
        views.course_delete,
        name="course_delete"
    ),

]