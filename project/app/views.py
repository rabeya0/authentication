from django.shortcuts import render, redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from app.models import*
@login_required
def home(r):
    return render(r,'home.html')

def log_inpage(r):
    if r.method=='POST':
        Username=r.POST.get('username')
        Password=r.POST.get('password')
        user=authenticate(r, username=Username, password=Password)

        if user:
            login(r,user)
            messages.success(r,'successfully login')
            return redirect('home')
        else:
            messages.warning(r,'invalid credentials')
        return redirect('log_inpage')
    return render(r,'log_in.html')

def log_out(r):
    logout(r)
    return redirect('log_inpage')

def sign_uppage(r):
    if r.method=='POST':
        Username=r.POST.get('username')
        Email=r.POST.get('email')
        user_type=r.POST.get('user_type')
        Password=r.POST.get('password')
        Confirm_Password=r.POST.get('confirm_password')


        user_exists=Coustomuser.objects.filter(username=Username).exists()

        if user_exists:
            messages.warning(r,'username already exists')
            return redirect('log_inpage')

        if Password==Confirm_Password:
            Coustomuser.objects.create_user(
                 username=Username,
                 email=Email,
                 user_type=user_type,
                 password=Password,   
            )
            return redirect('log_inpage')
        else:
            messages.warning(r,'both password not mathched')   
        return redirect('log_inpage')
    return render(r,'sign_up.html')