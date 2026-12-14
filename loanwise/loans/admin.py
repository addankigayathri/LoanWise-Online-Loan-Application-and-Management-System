
from django.contrib import admin
from .models import LoanApplication


@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'loan_type',
        'loan_amount',
        'created_at'
    )

    search_fields = ('name', 'email')

    list_filter = ('loan_type', 'created_at')
