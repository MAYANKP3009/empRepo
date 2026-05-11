from django.db import models


# Create your models here.
class Employee(models.Model):
    empID=models.IntegerField()
    ename=models.CharField(max_length=60)
    company=models.CharField(max_length=60)
    post=models.CharField(max_length=50)
    esal=models.IntegerField()
    phone_number = models.CharField(max_length=30)
    email=models.EmailField()
    address=models.TextField()

