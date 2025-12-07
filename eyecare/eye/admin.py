from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import *

admin.site.register(Doctor)
admin.site.register(Employee)
admin.site.register(Optician)
admin.site.register(Patient)
admin.site.register(Order)
admin.site.register(Bill)
