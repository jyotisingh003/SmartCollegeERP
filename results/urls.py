from django.urls import path
from . import views


urlpatterns = [

    # Result List
    path(
        "",
        views.result_list,
        name="result_list"
    ),


    # Add Result
    path(
        "add/",
        views.add_result,
        name="add_result"
    ),


    # Edit Result
    path(
        "edit/<int:id>/",
        views.edit_result,
        name="edit_result"
    ),


    # Delete Result
    path(
        "delete/<int:id>/",
        views.delete_result,
        name="delete_result"
    ),

]