import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','fbcrudproject.settings')
import django
django.setup()
from testApp.models import Employee
from random import *
from faker import Faker
fake1=Faker()

def phonegen():

    strtwd= randint(6,9)
    num=''+str(strtwd)
    for i in range(9):
        num= num+str(randint(0,9))
    return int(num)

def fakedata(n):
    for i in range(n):
        fempId = fake1.random_int(min=1000 ,max=9999)
        fename=fake1.name()
        fcompany = fake1.random_element(elements=('Infosys','Apple','Microsoft','TCS','WIPRO','Google','Facebook','Youtube','Amazon','Flipkart','Syntel','DELL','HP'))
        fpost = fake1.random_element(elements=('Tech Architecture','Project Manager','Program Manager','Java Developer','Python Developer','Cloud Architecture','Database Admin'))
        fsal=fake1.random_int(min=30000,max=100000)
        fphone = phonegen()
        femail = fake1.email()
        faddress = fake1.address()
        emp_record = Employee.objects.get_or_create(empID=fempId, ename=fename,company=fcompany,post=fpost,esal=fsal,phone_number=fphone,email=femail,address=faddress)

n=int(input('Enter Required Numbers of Employee:::'))
fakedata(n)
print(f'{n} Employee Details Inserted into Database')