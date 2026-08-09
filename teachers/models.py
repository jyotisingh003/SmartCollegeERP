from django.db import models


class Teacher(models.Model):

    name = models.CharField(max_length=100)

    subject = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(
        max_length=15,
        default="9999999999"
    )


    def __str__(self):
        return self.name