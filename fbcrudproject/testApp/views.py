from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from testApp.models import Employee
from testApp.forms import EmployeeForm

# Create your views here.
def home_view(request):
    return render(request,'testApp/home.html')
@login_required
def index_view(request):
    emp_list = Employee.objects.all()
    return render(request,'testApp/index.html',{'emp_list':emp_list})
@login_required
def javaemp_view(request):
    emp_list = Employee.objects.filter(post='Java Developer')
    return render(request, 'testApp/index.html', {'emp_list': emp_list})
@login_required
def pythonemp_view(request):
    emp_list = Employee.objects.filter(post='Python Developer')
    return render(request, 'testApp/index.html', {'emp_list': emp_list})
@login_required
def pmemp_view(request):
    emp_list = Employee.objects.filter(post='Project Manager')
    return render(request, 'testApp/index.html', {'emp_list': emp_list})

def insert_view(request):
    form=EmployeeForm()
    if request.method=='POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
             form.save()
        return redirect('/index')
    return render(request,'testApp/insertdata.html',{'form':form})
def delete_view(request,id):
    employee=Employee.objects.get(id=id)
    employee.delete()
    return redirect('/index')

def update_view(request,id):
    employee=Employee.objects.get(id=id)
    form=EmployeeForm(instance=employee)
    if request.method=='POST':
        form = EmployeeForm(request.POST,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('/index')
    return render(request,'testApp/updatedata.html',{'form':form})

