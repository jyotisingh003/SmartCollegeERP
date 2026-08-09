from django.urls import path
from . import views

urlpatterns = [

    # Teacher List
    path(
        '',
        views.teacher_list,
        name='teacher_list'
    ),

    # Add Teacher
    path(
        'add/',
        views.teacher_add,
        name='teacher_add'
    ),

    # Edit Teacher
    path(
        'edit/<int:id>/',
        views.teacher_edit,
        name='teacher_edit'
    ),

    # Delete Teacher
    path(
        'delete/<int:id>/',
        views.teacher_delete,
        name='teacher_delete'
    ),
]