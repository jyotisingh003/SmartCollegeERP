from django.shortcuts import render, redirect, get_object_or_404
from .models import Attendance
from .forms import AttendanceForm


def attendance_dashboard(request):

    total_attendance = Attendance.objects.count()

    return render(
        request,
        "attendance/attendance_dashboard.html",
        {
            "total_attendance": total_attendance
        }
    )


def attendance_list(request):

    attendances = Attendance.objects.all()

    return render(
        request,
        "attendance/attendance_list.html",
        {
            "attendances": attendances
        }
    )


def attendance_add(request):

    if request.method == "POST":

        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("attendance_list")

    else:
        form = AttendanceForm()

    return render(
        request,
        "attendance/attendance_form.html",
        {
            "form": form
        }
    )


def attendance_edit(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    if request.method == "POST":

        form = AttendanceForm(
            request.POST,
            instance=attendance
        )

        if form.is_valid():
            form.save()
            return redirect("attendance_list")

    else:
        form = AttendanceForm(
            instance=attendance
        )

    return render(
        request,
        "attendance/attendance_form.html",
        {
            "form": form
        }
    )


def attendance_delete(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    attendance.delete()

    return redirect("attendance_list")