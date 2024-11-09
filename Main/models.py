from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustUser(AbstractUser):
     is_admin =models.BooleanField(default=False)
     phone=models.IntegerField(null=True)
     # type =(
     #      ('User','User'),
     #      ('Doctor','Doctor')
     # )
     # role=models.CharField(max_length=100,choices=type,default="User")

     def __str__(self):
          return self.first_name

class Doctors(models.Model):
     name=models.CharField(max_length=50,null=True,blank=True)
     specialization=models.CharField(max_length=100)
     exp=models.CharField(max_length=40)
     place=models.CharField(max_length=100,null=True)
     phone = models.IntegerField(null=True)
     request=models.BooleanField(default=False)
     user=models.OneToOneField(CustUser,null=True,on_delete=models.CASCADE,related_name="user_doc")
     
     def __str__(self):
          return self.user.first_name
     
class AppointmentRequest(models.Model):
    doctor = models.ForeignKey(Doctors, on_delete=models.CASCADE)
    user = models.ForeignKey(CustUser, on_delete=models.CASCADE)
    verified = models.BooleanField(default=False)

    def __str__(self):
          return self.user.first_name 