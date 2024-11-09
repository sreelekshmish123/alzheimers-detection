from django.urls import path
from .views import *

urlpatterns = [
     path('home',MainPage.as_view(),name='main'),
    path('registration/',RegView.as_view(),name='reg'),
    path('tips/',TipsView.as_view(),name='tip'),
    path('profile/',ProfileView.as_view(),name='pro'),
    path('userprofile/',UserProfileView.as_view(),name='upro'),
    path('check/',CheckUpView.as_view(),name='check')
]