from django.contrib import admin

from django.urls import path,include

from loans import views

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('emi/', views.emi_calculator, name='emi'),

    path('eligibility/', views.eligibility, name='eligibility'),

    path('apply/', views.apply_loan, name='apply'),

    path('applications/', views.applications, name='applications'),

    path('register/', views.register, name='register'),
    
    path('accounts/', include('django.contrib.auth.urls')),

]