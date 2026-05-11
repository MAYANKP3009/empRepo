from django.contrib import admin
from django.db import models
from testApp.models import Employee
# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['empID','ename','company','post','esal','phone_number','email','address']

admin.site.register(Employee,EmployeeAdmin)
