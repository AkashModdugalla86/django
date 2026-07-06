from django.shortcuts import render

from employee_app.models import Employee

def fetchData(request):
    employee=Employee.objects.all()
    re
