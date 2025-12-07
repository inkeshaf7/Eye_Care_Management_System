from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *

def home(request):
    return render(request, 'home.html')

# PATIENT
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})

def patient_form(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'patient_form.html', {'form': form})


def patient_update(request, id):
    patient = get_object_or_404(Patient, id=id)
    form = PatientForm(request.POST or None, instance=patient)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'patient_form.html', {'form': form})

def patient_delete(request, id):
    patient = get_object_or_404(Patient, id=id)
    if request.method == "POST":
        patient.delete()
        return redirect('patient_list')
    return render(request, 'patient_confirm_delete.html', {'patient': patient})







# DOCTOR
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

def doctor_form(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('doctor_list')
    return render(request, 'doctor_form.html', {'form': form})

# Doctor Update
def doctor_update(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        return redirect('doctor_list')
    return render(request, 'doctor_form.html', {'form': form})

# Doctor Delete
def doctor_delete(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    if request.method == "POST":
        doctor.delete()
        return redirect('doctor_list')
    return render(request, 'doctor_confirm_delete.html', {'doctor': doctor})




# EMPLOYEE
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee_list.html', {'employees': employees})

def employee_form(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'employee_form.html', {'form': form})


# Employee Update
def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'employee_form.html', {'form': form})

# Employee Delete
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == "POST":
        employee.delete()
        return redirect('employee_list')
    return render(request, 'employee_confirm_delete.html', {'employee': employee})





# OPTICIAN
def optician_list(request):
    opticians = Optician.objects.all()
    return render(request, 'optician_list.html', {'opticians': opticians})

def optician_form(request):
    form = OpticianForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('optician_list')
    return render(request, 'optician_form.html', {'form': form})

# BILL
def bill_list(request):
    bills = Bill.objects.all()
    return render(request, 'bill_list.html', {'bills': bills})

def bill_form(request):
    form = BillForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('bill_list')
    return render(request, 'bill_form.html', {'form': form})

# ORDER
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'order_list.html', {'orders': orders})

def order_form(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('order_list')
    return render(request, 'order_form.html', {'form': form})



# views.py
from django.db.models import Q

def patient_list(request):
    search_query = request.GET.get('search', '')

    patients = Patient.objects.all()

    # Search by name, email, or phone
    if search_query:
        patients = patients.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )

    return render(request, 'patient_list.html', {
        'patients': patients,
        'search_query': search_query,
    })


