
from django.contrib import admin
from django.urls import path,include

from .import views

urlpatterns = [
 
 path('', views.home, name='home'),

    path('patients/', views.patient_list, name='patient_list'),
    path('patients/add/', views.patient_form, name='patient_form'),
    

    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/add/', views.doctor_form, name='doctor_form'),
    path('doctors/update/<int:id>/', views.doctor_update, name='doctor_update'),
    path('doctors/delete/<int:id>/', views.doctor_delete, name='doctor_delete'),


    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_form, name='employee_form'),
    path('employees/update/<int:id>/', views.employee_update, name='employee_update'),
    path('employees/delete/<int:id>/', views.employee_delete, name='employee_delete'),


    path('opticians/', views.optician_list, name='optician_list'),
    path('opticians/add/', views.optician_form, name='optician_form'),

    path('bills/', views.bill_list, name='bill_list'),
    path('bills/add/', views.bill_form, name='bill_form'),
    

    path('orders/', views.order_list, name='order_list'),
    path('orders/add/', views.order_form, name='order_form'),
     path('patients/update/<int:id>/', views.patient_update, name='patient_update'),
    path('patients/delete/<int:id>/', views.patient_delete, name='patient_delete'),
 
]
