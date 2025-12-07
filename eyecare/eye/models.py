from django.db import models

# Create your models here.
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Optician(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField()
    medical_history = models.TextField()
    diagnosis_notes = models.TextField(blank=True)
    assigned_doctor = models.ForeignKey(Doctor, on_delete=models.SET_NULL, null=True)
    ward = models.CharField(max_length=50, blank=True)
    revisit_date = models.DateField(null=True, blank=True)
    discharge_summary = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    ORDER_FROM_CHOICES = [
        ('Hospital', 'Hospital'),
        ('Direct Customer', 'Direct Customer')
    ]
    optician = models.ForeignKey(Optician, on_delete=models.CASCADE)
    order_from = models.CharField(max_length=20, choices=ORDER_FROM_CHOICES)
    description = models.TextField()
    order_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.order_from} - {self.description[:20]}"

class Bill(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    created_by = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Bill #{self.id} - {self.patient.name}"
