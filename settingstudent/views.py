from django.shortcuts import render,redirect,get_object_or_404
from django.urls import path
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponse
from .models import Studentsignup
import random
from django.core.mail import send_mail
from django.conf import settings as django_settings
from django.contrib.auth.hashers import make_password, check_password


# Create your views here.
def loginn(request):
    
    if request.method=='POST':
        email=request.POST.get("emailaddress")
        password=request.POST.get("passwordemail")
        
        if Studentsignup.objects.filter(email=email).exists():
            data=get_object_or_404(Studentsignup,email=email)  # getting data from database  to all data by email
            request.session['name']=data.name
            request.session['gmail']=data.email
            request.session['degree']=data.degree
            request.session['universityid']=data.universityid
            user = Studentsignup.objects.get(email=email)
            if check_password(password, user.password):
                return redirect("main")
            else:
                messages.error(request, "Invalid  password.")
                return redirect("login")
        else:
            messages.error(request, "Invalid email or password.")
            return redirect("login")
        
        
    return render(request, 'loginsignup.html')
@login_required
def mainn(request):
    data={
        'name': request.session.get('name'),
        'degree':request.session.get('degree'),
        'gmail':request.session.get('gmail'),
    }
    return render(request,'main.html',{'data1':data})
def signup(request):
    if request.method=='POST':
        name=request.POST.get("fullname")
        universityid=request.POST.get("universityid")
        email=request.POST.get("email")
        password=request.POST.get("password")
        confirm_password=request.POST.get("confirm_password")
        degree=request.POST.get("degree")
        if password!=confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")
        if Studentsignup.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("signup")
        else:
            hashed_password = make_password(password)
            create_entry=Studentsignup.objects.create(name=name,universityid=universityid,email=email,password=hashed_password,degree=degree)
            create_entry.save()
            return redirect("login")
    return render(request,'signup.html')
def forgetpassword(request):
    if request.method=='POST':
        temail=request.POST.get("email")
        new_password=request.POST.get("newpassword")
        confirm_password=request.POST.get("confirmpassword")
        otp=random.randint(000000,999999)
        request.session['email']=temail
        request.session['otp']=otp
        request.session['new_password']=new_password
        # if Studentsignup.objects.filter(email=email).exists():
        send_mail(
                    subject=" bbdit student-signup otp verification",
                    message=f" student-signup otp is {otp}",
                    from_email=django_settings.EMAIL_HOST_USER,
                    recipient_list=[temail],
                    fail_silently=False,
                    )
        return redirect("otpverification")
        
        
    return render(request,'forgetpassword.html')
def otpverification(request):
    if request.method=='POST':
        validotp=request.session.get('otp')
        enterotp=(request.POST.get("otp1")+request.POST.get("otp2") +request.POST.get("otp3")+request.POST.get("otp4")+request.POST.get("otp5")+request.POST.get("otp6")).strip()
        otp=str(enterotp).strip()
        email=request.session.get('email')
        new_password=request.session.get('new_password')
        c=make_password(new_password)
        
        if otp!=str(validotp):
            messages.error(request, "Invalid OTP.")
            return redirect("otpverification")
        else:
                if Studentsignup.objects.filter(email=email).exists():

                    data=Studentsignup.objects.get(email=email)
                    data.password=c
                    data.save()
                    return redirect("login")
        

            
        
        
    return render(request,'otpverification.html')
def adminpannel(request):
    data={
            'name': request.session.get('name'),
            'degree':request.session.get('degree'),
            'gmail':request.session.get('gmail'),
            'universityid':request.session.get('universityid')
        }
    return render(request,"studentloginview.html",{'data1':data})
def settings(request):
    data={
            'name': request.session.get('name'),
            'degree':request.session.get('degree'),
            'gmail':request.session.get('gmail'),
            'universityid':request.session.get('universityid')    
        }
    return render(request,'setting.html', {'data1': data})