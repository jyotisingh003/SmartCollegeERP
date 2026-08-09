from django.db import models


class Student(models.Model):

    COURSE_CHOICES = [
        ("MCA", "MCA"),
        ("BCA", "BCA"),
        ("B.Tech", "B.Tech"),
        ("MBA", "MBA"),
    ]

    name = models.CharField(
        max_length=100
    )

    roll_no = models.IntegerField()

    email = models.EmailField(
        unique=True
    )

    course = models.CharField(
        max_length=20,
        choices=COURSE_CHOICES,
        default="MCA"
    )

    def __str__(self):
        return self.name