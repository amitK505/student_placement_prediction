
from os import name

from django.urls import path
from settingstudent import views

urlpatterns = [
    
    path('', views.loginn, name='login'),
    path('main/', views.mainn, name='main'),
    path('signup/',views.signup,name='signup'),
    path('forgetpassword/',views.forgetpassword,name='forgetpassword'),
    path('forgetpassword/otpverification/',views.otpverification,name='otpverification'),
    path('main/adminpannel/',views.adminpannel,name='adminpannel'),
    path('main/setting/',views.settings,name='setting'),
    

]