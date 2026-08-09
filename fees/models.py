from django.db import models
from students.models import Student


class Fee(models.Model):

    STATUS = (
        ('Paid', 'Paid'),
        ('Pending', 'Pending'),
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    paid_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    due_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    payment_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS
    )

    def save(self, *args, **kwargs):
        self.due_amount = self.amount - self.paid_amount

        if self.due_amount <= 0:
            self.status = "Paid"
        else:
            self.status = "Pending"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.student.name