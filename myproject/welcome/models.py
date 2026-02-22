from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    designation=models.CharField(max_length=100)
    email_address=models.CharField(max_length=100,unique=True)
    phone_number=models.CharField(max_length=13,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.first_name