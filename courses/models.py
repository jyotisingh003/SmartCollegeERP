from django.db import models


class Course(models.Model):

    name = models.CharField(
        max_length=100
    )

    code = models.CharField(
        max_length=20,
        unique=True
    )

    duration = models.CharField(
        max_length=50
    )

    department = models.CharField(
        max_length=100
    )

    subjects = models.TextField(
        blank=True,
        default=""
    )

    def __str__(self):
        return self.name