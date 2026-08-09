from django.shortcuts import render

from students.models import Student
from teachers.models import Teacher
from departments.models import Department
from courses.models import Course

from attendance.models import Attendance
from fees.models import Fee
from results.models import Result


def dashboard(request):

    # =========================
    # BASIC COUNTS
    # =========================

    student_count = Student.objects.count()
    teacher_count = Teacher.objects.count()
    department_count = Department.objects.count()
    course_count = Course.objects.count()


    # =========================
    # ATTENDANCE
    # =========================

    total_attendance = Attendance.objects.count()

    present_count = Attendance.objects.filter(
        status="Present"
    ).count()

    absent_count = Attendance.objects.filter(
        status="Absent"
    ).count()


    if total_attendance > 0:
        attendance_percentage = round(
            (present_count / total_attendance) * 100,
            1
        )
    else:
        attendance_percentage = 0


    # =========================
    # FEES
    # =========================

    total_fees = sum(
        fee.amount for fee in Fee.objects.all()
    )

    total_paid = sum(
        fee.paid_amount for fee in Fee.objects.all()
    )

    total_due = sum(
        fee.due_amount for fee in Fee.objects.all()
    )

    pending_fees = Fee.objects.filter(
        status="Pending"
    ).count()

    paid_fees = Fee.objects.filter(
        status="Paid"
    ).count()


    # =========================
    # RESULTS
    # =========================

    total_results = Result.objects.count()

    passed_results = Result.objects.filter(
        marks__gte=40
    ).count()

    failed_results = Result.objects.filter(
        marks__lt=40
    ).count()


    if total_results > 0:
        pass_percentage = round(
            (passed_results / total_results) * 100,
            1
        )
    else:
        pass_percentage = 0


    # =========================
    # RECENT STUDENTS
    # =========================

    recent_students = Student.objects.order_by(
        "-id"
    )[:5]


    # =========================
    # RECENT RESULTS
    # =========================

    recent_results = Result.objects.select_related(
        "student"
    ).order_by("-id")[:5]


    # =========================
    # CONTEXT
    # =========================

    context = {

        # Basic
        "student_count": student_count,
        "teacher_count": teacher_count,
        "department_count": department_count,
        "course_count": course_count,

        # Attendance
        "total_attendance": total_attendance,
        "present_count": present_count,
        "absent_count": absent_count,
        "attendance_percentage": attendance_percentage,

        # Fees
        "total_fees": total_fees,
        "total_paid": total_paid,
        "total_due": total_due,
        "paid_fees": paid_fees,
        "pending_fees": pending_fees,

        # Results
        "total_results": total_results,
        "passed_results": passed_results,
        "failed_results": failed_results,
        "pass_percentage": pass_percentage,

        # Recent
        "recent_students": recent_students,
        "recent_results": recent_results,
    }


    return render(
        request,
        "dashboard.html",
        context
    )