from django import forms
from .models import *

from django.contrib.auth.forms import UserCreationForm


class LogForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Username","class":"form-control","style":"border-radius: 0.75rem; "}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"Password","class":"form-control","style":"border-radius: 0.75rem; "}))

class DoctorForm(forms.ModelForm):
    class Meta:
        model=Doctors
        fields=['specialization','exp','place','phone','user']   
    specialization=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Specialization","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px;"}))
    exp=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Experience","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))    
    place=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Place","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))
    phone=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Phone","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))

class Reg(UserCreationForm):
    class Meta:
        model=CustUser
        fields=['first_name','last_name','email','username','password1','password2']   
    first_name=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Firstname","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px;"}))
    last_name=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Lastname","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))    
    username=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Username","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))
    # role=forms.RadioSelect()
    email=forms.CharField(widget=forms.TextInput(attrs={"placeholder":"Email","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))
    password1=forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"Password","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "}))
    password2=forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"Confirm Password","class":"form-control","style":"border-radius: 0.5rem;padding:10px 50px; "})) 




class AppointmentRequestForm(forms.ModelForm):
    class Meta:
        model = AppointmentRequest
        fields = ['doctor']
