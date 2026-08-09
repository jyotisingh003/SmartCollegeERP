
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from students.models import Student
from courses.models import Course
from fees.models import Fee
from attendance.models import Attendance
from results.models import Result


# ==================================================
# CHATBOT PAGE
# ==================================================

def chatbot(request):
    return render(request, "chatbot/chatbot.html")


# ==================================================
# CHAT API
# ==================================================

@csrf_exempt
def chat_api(request):

    if request.method != "POST":
        return JsonResponse(
            {
                "reply": "Only POST requests are allowed."
            },
            status=405
        )

    message = request.POST.get("message", "").strip()

    if not message:
        return JsonResponse(
            {
                "reply": "Please type a message."
            }
        )

    text = message.lower()

    # ==================================================
    # GREETING
    # ==================================================

    if text in [
        "hi",
        "hello",
        "hey",
        "hy",
        "hii",
        "hyy",
        "hlo",
        "namaste"
    ]:

        reply = (
            "Hello! 👋 Welcome to Smart College ERP.\n\n"
            "I can help you with:\n"
            "• Students\n"
            "• MCA\n"
            "• Subjects\n"
            "• Attendance\n"
            "• Fees\n"
            "• Teachers\n"
            "• Results"
        )

    # ==================================================
    # THANK YOU
    # ==================================================

    elif (
        "thank" in text
        or "thanks" in text
        or "dhanyawad" in text
    ):

        reply = (
            "You're welcome! 😊\n"
            "I'm always here to help you with "
            "Smart College ERP."
        )

    # ==================================================
    # HOW MANY MCA STUDENTS
    # ==================================================

    elif (
        "mca" in text
        and "student" in text
        and (
            "how many" in text
            or "kitne" in text
            or "number" in text
            or "count" in text
            or "total" in text
        )
    ):

        count = Student.objects.filter(
            course__iexact="MCA"
        ).count()

        reply = (
            f"There are currently {count} MCA students "
            "in the Smart College ERP database."
        )

    # ==================================================
    # SHOW MCA STUDENTS
    # ==================================================

    elif (
        "mca" in text
        and (
            "student" in text
            or "students" in text
            or "kaun" in text
            or "kon" in text
        )
        and "subject" not in text
        and "attendance" not in text
        and "fee" not in text
        and "result" not in text
    ):

        students = Student.objects.filter(
            course__iexact="MCA"
        )

        if students.exists():

            data = []

            for student in students:
                data.append(
                    f"• {student.name} — "
                    f"Roll No: {student.roll_no}"
                )

            reply = (
                "MCA students in the database:\n\n"
                + "\n".join(data)
            )

        else:

            reply = "No MCA students found."

    # ==================================================
    # MCA SUBJECTS
    # ==================================================

    elif (
        "mca" in text
        and (
            "subject" in text
            or "subjects" in text
        )
    ):

        course = Course.objects.filter(
            name__iexact="MCA"
        ).first()

        if course and course.subjects:

            subjects = [
                subject.strip()
                for subject in course.subjects.split(",")
                if subject.strip()
            ]

            reply = "MCA Subjects 📚\n\n"

            for index, subject in enumerate(subjects, 1):
                reply += f"{index}. {subject}\n"

        else:

            reply = (
                "MCA subjects are not available yet."
            )

    # ==================================================
    # MCA COURSE DURATION
    # ==================================================

    elif (
        "mca" in text
        and (
            "duration" in text
            or "course duration" in text
            or "how long" in text
            or "kitne saal" in text
            or "kitne year" in text
            or "duration kya" in text
        )
    ):

        course = Course.objects.filter(
            name__iexact="MCA"
        ).first()

        if course:

            reply = (
                f"MCA course duration is "
                f"{course.duration}."
            )

        else:

            reply = (
                "MCA course information "
                "is not available."
            )

    # ==================================================
    # ATTENDANCE
    # ==================================================

    elif (
        "attendance" in text
        or "attendence" in text
        or "present" in text
        or "absent" in text
        or "classes" in text
        or "class" in text
    ):

        # ----------------------------------------------
        # MCA ATTENDANCE
        # ----------------------------------------------

        if "mca" in text:

            records = Attendance.objects.filter(
                course__name__iexact="MCA"
            )

            total = records.count()

            present = records.filter(
                status="Present"
            ).count()

            absent = records.filter(
                status="Absent"
            ).count()

            if total == 0:

                reply = (
                    "No MCA attendance records found."
                )

            else:

                percentage = round(
                    (present / total) * 100,
                    2
                )

                reply = (
                    "MCA Attendance 📊\n\n"
                    f"Total Classes: {total}\n"
                    f"Present: {present}\n"
                    f"Absent: {absent}\n"
                    f"Attendance: {percentage}%"
                )

        # ----------------------------------------------
        # STUDENT ATTENDANCE
        # ----------------------------------------------

        else:

            found_student = None

            for student in Student.objects.all():

                if student.name.lower() in text:

                    found_student = student
                    break

            if found_student:

                records = Attendance.objects.filter(
                    student=found_student
                )

                total = records.count()

                present = records.filter(
                    status="Present"
                ).count()

                absent = records.filter(
                    status="Absent"
                ).count()

                if total == 0:

                    reply = (
                        f"No attendance records found "
                        f"for {found_student.name}."
                    )

                else:

                    percentage = round(
                        (present / total) * 100,
                        2
                    )

                    reply = (
                        f"Attendance for "
                        f"{found_student.name} 📊\n\n"
                        f"Total Classes: {total}\n"
                        f"Present: {present}\n"
                        f"Absent: {absent}\n"
                        f"Attendance: {percentage}%"
                    )

            else:

                reply = (
                    "Please mention the student name.\n\n"
                    "Examples:\n"
                    "• Suman attendance\n"
                    "• Suman kitni classes mein present tha?\n"
                    "• JYOTI attendance\n"
                    "• MCA attendance"
                )

    # ==================================================
    # FEES
    # ==================================================

    elif (
        "fee" in text
        or "fees" in text
        or "fees kitni" in text
        or "fees kitne" in text
        or "fee kitni" in text
        or "paise" in text
    ):

        # ----------------------------------------------
        # MCA FEES
        # ----------------------------------------------

        if "mca" in text:

            students = Student.objects.filter(
                course__iexact="MCA"
            )

            fees = Fee.objects.filter(
                student__in=students
            )

            total_amount = sum(
                fee.amount for fee in fees
            )

            paid_amount = sum(
                fee.paid_amount for fee in fees
            )

            due_amount = sum(
                fee.due_amount for fee in fees
            )

            pending = fees.filter(
                status="Pending"
            ).count()

            reply = (
                "MCA Fee Summary 📚💰\n\n"
                f"Total Fee Records: {fees.count()}\n"
                f"Total Amount: ₹{total_amount}\n"
                f"Paid Amount: ₹{paid_amount}\n"
                f"Due Amount: ₹{due_amount}\n"
                f"Pending Records: {pending}"
            )

        # ----------------------------------------------
        # STUDENT-WISE FEES
        # ----------------------------------------------

        else:

            found_student = None

            for student in Student.objects.all():

                if student.name.lower() in text:

                    found_student = student
                    break

            if found_student:

                fees = Fee.objects.filter(
                    student=found_student
                )

                if not fees.exists():

                    reply = (
                        f"No fee records found for "
                        f"{found_student.name}."
                    )

                else:

                    total_amount = sum(
                        fee.amount for fee in fees
                    )

                    paid_amount = sum(
                        fee.paid_amount for fee in fees
                    )

                    due_amount = sum(
                        fee.due_amount for fee in fees
                    )

                    pending = fees.filter(
                        status="Pending"
                    ).count()

                    reply = (
                        f"Fee Summary for "
                        f"{found_student.name} 💰\n\n"
                        f"Total Fee: ₹{total_amount}\n"
                        f"Paid: ₹{paid_amount}\n"
                        f"Due: ₹{due_amount}\n"
                        f"Pending Records: {pending}"
                    )

            else:

                reply = (
                    "Please mention the student name.\n\n"
                    "Examples:\n"
                    "• Suman fees\n"
                    "• Suman ki fees kitni hai?\n"
                    "• Suman pending fees\n"
                    "• MCA fees"
                )

    # ==================================================
    # RESULTS
    # ==================================================

    elif (
        "result" in text
        or "results" in text
        or "marks" in text
        or "grade" in text
    ):

        found_student = None

        for student in Student.objects.all():

            if student.name.lower() in text:

                found_student = student
                break

        # ----------------------------------------------
        # STUDENT RESULT
        # ----------------------------------------------

        if found_student:

            results = Result.objects.filter(
                student=found_student
            ).order_by("subject")

            if not results.exists():

                reply = (
                    f"No result records found for "
                    f"{found_student.name}."
                )

            else:

                data = []

                total_marks = 0
                passed = 0
                failed = 0

                for result in results:

                    total_marks += result.marks

                    if result.marks >= 40:
                        passed += 1
                    else:
                        failed += 1

                    data.append(
                        f"• {result.subject}: "
                        f"{result.marks} marks — "
                        f"Grade {result.grade} — "
                        f"{result.remarks}"
                    )

                average = round(
                    total_marks / results.count(),
                    2
                )

                reply = (
                    f"Result for {found_student.name} 📊\n\n"
                    + "\n".join(data)
                    + "\n\n"
                    f"Total Subjects: {results.count()}\n"
                    f"Average Marks: {average}\n"
                    f"Passed: {passed}\n"
                    f"Failed: {failed}"
                )

        # ----------------------------------------------
        # MCA RESULTS
        # ----------------------------------------------

        elif "mca" in text:

            students = Student.objects.filter(
                course__iexact="MCA"
            )

            results = Result.objects.filter(
                student__in=students
            )

            if not results.exists():

                reply = (
                    "No MCA result records found."
                )

            else:

                data = []

                for result in results:

                    data.append(
                        f"• {result.student.name} — "
                        f"{result.subject}: "
                        f"{result.marks} marks "
                        f"(Grade {result.grade})"
                    )

                reply = (
                    "MCA Student Results 📊\n\n"
                    + "\n".join(data)
                )

        else:

            reply = (
                "Please mention the student name.\n\n"
                "Examples:\n"
                "• Suman result\n"
                "• Suman marks\n"
                "• Suman grade\n"
                "• MCA results"
            )

    # ==================================================
    # TEACHERS
    # ==================================================

    elif (
        "teacher" in text
        or "teachers" in text
    ):

        reply = (
            "You can manage teacher records "
            "from the Teachers section."
        )

    # ==================================================
    # STUDENTS
    # ==================================================

    elif (
        "student" in text
        or "students" in text
    ):

        reply = (
            "You can manage student records "
            "from the Students section."
        )

    # ==================================================
    # DEFAULT
    # ==================================================

    else:

        reply = (
            "I couldn't understand that yet. 🤖\n\n"
            "Try asking:\n"
            "• How many MCA students?\n"
            "• MCA mein kaun kaun se students hain?\n"
            "• MCA subjects kya hain?\n"
            "• MCA course duration kya hai?\n"
            "• Suman ki fees kitni hai?\n"
            "• Suman attendance\n"
            "• Suman kitni classes mein present tha?\n"
            "• Suman result\n"
            "• MCA results"
        )

    return JsonResponse(
        {
            "reply": reply
        }
    )

