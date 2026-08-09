from django.urls import path
from . import views

urlpatterns = [

    # Department List
    path(
        '',
        views.department_list,
        name='department_list'
    ),

    # Add Department
    path(
        'add/',
        views.department_add,
        name='department_add'
    ),

    # Edit Department
    path(
        'edit/<int:pk>/',
        views.department_edit,
        name='department_edit'
    ),

    # Delete Department
    path(
        'delete/<int:pk>/',
        views.department_delete,
        name='department_delete'
    ),

]