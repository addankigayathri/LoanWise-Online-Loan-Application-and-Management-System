from django import forms
from .models import LoanApplication

class LoanApplicationForm(forms.ModelForm):

    class Meta:

        model = LoanApplication

        fields = [
            'name',
            'email',
            'phone',
            'loan_type',
            'loan_amount',
            'annual_income',
            'loan_tenure'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['loan_type'].choices = [
            ('', 'Select Loan Type'),
            *LoanApplication._meta.get_field('loan_type').choices
        ]