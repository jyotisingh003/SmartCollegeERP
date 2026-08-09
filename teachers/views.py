
from django.shortcuts import render, redirect, get_object_or_404

from .models import Teacher
from .forms import TeacherForm


# Teacher List
def teacher_list(request):

    teachers = Teacher.objects.all()

    return render(
        request,
        'teachers/teacher_list.html',
        {
            'teachers': teachers
        }
    )


# Add Teacher
def teacher_add(request):

    if request.method == 'POST':

        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('teacher_list')

    else:

        form = TeacherForm()

    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form': form
        }
    )


# Edit Teacher
def teacher_edit(request, id):

    teacher = get_object_or_404(
        Teacher,
        id=id
    )

    if request.method == 'POST':

        form = TeacherForm(
            request.POST,
            instance=teacher
        )

        if form.is_valid():
            form.save()
            return redirect('teacher_list')

    else:

        form = TeacherForm(
            instance=teacher
        )

    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form': form,
            'teacher': teacher
        }
    )


# Delete Teacher
def teacher_delete(request, id):

    teacher = get_object_or_404(
        Teacher,
        id=id
    )

    if request.method == 'POST':

        teacher.delete()

        return redirect('teacher_list')

    return render(
        request,
        'teachers/teacher_confirm_delete.html',
        {
            'teacher': teacher
        }
    )

