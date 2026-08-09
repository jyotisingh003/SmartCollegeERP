from django.shortcuts import render, redirect, get_object_or_404
from .forms import FeeForm
from .models import Fee


# Fee List
def fees_list(request):
    fees = Fee.objects.all()

    return render(
        request,
        "fees/fees_list.html",
        {
            "fees": fees
        }
    )


# Add Fee
def add_fee(request):

    if request.method == "POST":
        form = FeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("fees_list")

    else:
        form = FeeForm()

    return render(
        request,
        "fees/fee_form.html",
        {
            "form": form
        }
    )


# Edit Fee
def edit_fee(request, id):

    fee = get_object_or_404(Fee, id=id)

    if request.method == "POST":

        form = FeeForm(
            request.POST,
            instance=fee
        )

        if form.is_valid():
            form.save()
            return redirect("fees_list")

    else:

        form = FeeForm(
            instance=fee
        )

    return render(
        request,
        "fees/fee_form.html",
        {
            "form": form
        }
    )


# Delete Fee
def delete_fee(request, id):

    fee = get_object_or_404(
        Fee,
        id=id
    )

    fee.delete()

    return redirect("fees_list")