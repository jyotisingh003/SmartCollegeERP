from django.db import models
from students.models import Student


class Result(models.Model):

    GRADE_CHOICES = (

        ("A+", "A+"),
        ("A", "A"),
        ("B+", "B+"),
        ("B", "B"),
        ("C", "C"),
        ("Fail", "Fail"),

    )


    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )


    subject = models.CharField(
        max_length=100
    )


    marks = models.IntegerField()


    grade = models.CharField(
        max_length=10,
        choices=GRADE_CHOICES,
        blank=True
    )


    remarks = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )


    def save(self, *args, **kwargs):

        # Automatic Grade Calculation

        if self.marks >= 90:
            self.grade = "A+"

        elif self.marks >= 80:
            self.grade = "A"

        elif self.marks >= 70:
            self.grade = "B+"

        elif self.marks >= 60:
            self.grade = "B"

        elif self.marks >= 40:
            self.grade = "C"

        else:
            self.grade = "Fail"


        # Automatic Remarks

        if self.marks >= 40:
            self.remarks = "Pass"

        else:
            self.remarks = "Fail"


        super().save(*args, **kwargs)



    def __str__(self):

        return f"{self.student.name} - {self.subject}"