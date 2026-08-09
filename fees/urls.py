from django.urls import path
from . import views

urlpatterns = [

    # Fee List
    path(
        "",
        views.fees_list,
        name="fees_list"
    ),

    # Add Fee
    path(
        "add/",
        views.add_fee,
        name="add_fee"
    ),

    # Edit Fee
    path(
        "edit/<int:id>/",
        views.edit_fee,
        name="edit_fee"
    ),

    # Delete Fee
    path(
        "delete/<int:id>/",
        views.delete_fee,
        name="delete_fee"
    ),

]