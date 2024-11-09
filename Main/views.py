from django.shortcuts import render,redirect
from django.views.generic import TemplateView,FormView,CreateView,View
from django.urls import reverse_lazy
from django.contrib.auth import authenticate,login
from .models import *
from .forms import *
from django.http import HttpResponseBadRequest

from django.http import JsonResponse, HttpResponseNotAllowed
import requests
import json
from django.views.decorators.csrf import csrf_exempt
from .alzhiemers import *

model_path = "D:/Alzhimer's/Main/my_model.h5"


class LoginView(FormView):
    template_name="login.html"
    form_class=LogForm
    def post(self,request,*args,**kwargs):
        log_form=LogForm(data=request.POST)
        if log_form.is_valid():  
            us=log_form.cleaned_data.get('username')
            ps=log_form.cleaned_data.get('password')
            user=authenticate(request,username=us,password=ps)
            if user: 
                login(request,user)
                if user.is_superuser == 1 :
                   return redirect('dh')
                else:
                    return redirect('main')
            else:
                return render(request,'login.html',{"form":log_form})
        else:
            return render(request,'login.html',{"form":log_form}) 
        

class RegView(CreateView):
     form_class=Reg
     template_name="reg.html"
     model=CustUser
     success_url=reverse_lazy("log")  


class MainPage(TemplateView):
    template_name = 'main.html'
    

class TipsView(TemplateView):
    template_name="tips.html"


class ProfileView(TemplateView):
    template_name='profile.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["data"]=Doctors.objects.get(user=self.request.user)
        return context

class UserProfileView(TemplateView):
    template_name='userprofile.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(self.request.user.id)
        context["data"]=CustUser.objects.get(id=self.request.user.id)
        return context
   
class CheckUpView(View):
    def get(self, request):
        return render(request, "checkup.html")
    def post(self, request):
        image = request.FILES.get('image')     
        if not image:
            return render(request, "checkup.html", {'error': 'Please upload an image.'})
        cat=classify_image(model_path,image)
        return render(request,"checkup.html",{'response': cat})
    


from django.shortcuts import redirect
from django.contrib.auth import logout as auth_logout


def custom_logout(request):
    auth_logout(request)
    return redirect('log')