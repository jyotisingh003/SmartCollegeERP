from django.shortcuts import render

from students.models import Student
from teachers.models import Teacher
from departments.models import Department
from courses.models import Course
from fees.models import Fee


def dashboard(request):

    context = {
        "student_count": Student.objects.count(),
        "teacher_count": Teacher.objects.count(),
        "department_count": Department.objects.count(),
        "course_count": Course.objects.count(),
        "fee_count": Fee.objects.count(),
    }

    return render(request, "dashboard.html", context)