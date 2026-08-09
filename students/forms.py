from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            "name",
            "roll_no",
            "email",
            "course",
        ]

        widgets = {
            "course": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),
        }