from django.shortcuts import render, redirect, get_object_or_404
from .models import Course
from .forms import CourseForm


# Course List
def course_list(request):

    courses = Course.objects.all()

    return render(
        request,
        "courses/course_list.html",
        {
            "courses": courses
        }
    )


# Add Course
def course_add(request):

    if request.method == "POST":

        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("course_list")


    else:

        form = CourseForm()


    return render(
        request,
        "courses/course_form.html",
        {
            "form": form
        }
    )



# Edit Course
def course_edit(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )


    if request.method == "POST":

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():
            form.save()
            return redirect("course_list")


    else:

        form = CourseForm(
            instance=course
        )


    return render(
        request,
        "courses/course_form.html",
        {
            "form": form
        }
    )



# Delete Course
def course_delete(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )

    course.delete()

    return redirect("course_list")