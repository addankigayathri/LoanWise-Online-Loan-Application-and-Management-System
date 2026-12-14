from django.db import models

class LoanApplication(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    LOAN_TYPES = [
    ('personal', 'Personal Loan'),
    ('home', 'Home Loan'),
    ('education', 'Education Loan'),
    ('business', 'Business Loan'),
    ('car', 'Car Loan'),
    ('gold', 'Gold Loan'),
   ]

    loan_type = models.CharField(
       max_length=20,
       choices=LOAN_TYPES
   )

    loan_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    annual_income = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    loan_tenure = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name