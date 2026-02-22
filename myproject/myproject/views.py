from django.http import HttpResponse
from django.shortcuts import render
from welcome.models import Employee
def home(request):
    employee=Employee.objects.all()
    context={
        'employees': employee,
        
    }
    return render(request,"home.html",context)