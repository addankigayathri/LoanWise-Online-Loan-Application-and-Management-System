from django.shortcuts import render, redirect

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from .forms import LoanApplicationForm

from .models import LoanApplication

# Home page

def home(request):

    return render(request, 'loans/home.html')

# EMI Calculator

def emi_calculator(request):

    emi = None

    if request.method == 'POST':

        principal = float(request.POST.get('amount'))

        annual_rate = float(request.POST.get('rate'))

        years = int(request.POST.get('years'))

        monthly_rate = annual_rate / (12 * 100)

        months = years * 12

        if monthly_rate == 0:

            emi = principal / months

        else:

            emi = (
                principal
                * monthly_rate
                * (1 + monthly_rate) ** months
            ) / (
                (1 + monthly_rate) ** months - 1
            )

        emi = round(emi, 2)

    return render(
        request,
        'loans/emi.html',
        {'emi': emi}
    )

# Loan Eligibility Calculator

def eligibility(request):

    result = None

    if request.method == 'POST':

        income = float(request.POST.get('income'))

        existing_emi = float(request.POST.get('existing_emi'))

        new_emi = float(request.POST.get('new_emi'))

        total_emi = existing_emi + new_emi

        if income > 0 and total_emi <= income * 0.40:

            result = "Your loan appears affordable based on this basic estimate."

        else:

            result = "Your requested EMI exceeds the basic affordability limit."

    return render(
        request,
        'loans/eligibility.html',
        {'result': result}
    )

# Loan Application

def apply_loan(request):

    if request.method == 'POST':

        form = LoanApplicationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('applications')

    else:

        form = LoanApplicationForm()

    return render(
        request,
        'loans/apply.html',
        {'form': form}
    )

# Application History

def applications(request):

    data = LoanApplication.objects.all().order_by('-created_at')

    return render(
        request,
        'loans/applications.html',
        {'applications': data}
    )


def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('home')

    else:

        form = UserCreationForm()

    return render(request, 'loans/register.html', {
        'form': form
    })