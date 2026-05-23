from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile
from .forms import UserUpdateForm,ProfileUpdateForm
from .utils import send_registration_emails

# Create your views here.



# ---------------login view------------

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request,username=username,password=password)
        

        if user is not None:
            login(request,user)
            print(user.profile.role)
            if user.profile.role == "ADMIN":
                return redirect('admin_dashboard')
            else:
                return redirect('home')
            
        else:
            messages.error(request,'Invalied Username or Password')

    return render(request,'login.html')    

def logout_view(request):
    logout(request)
    return redirect('login')
    

# --------------register view--------------

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        if request.POST.get('roll_number') != '':
            roll_number = request.POST.get('roll_number')
    
        if request.POST.get('department') != '':
            department = request.POST.get('department')

        if request.POST.get('year_of_admission') != '':    
            year_of_admission = request.POST.get('year_of_admission')
        
       
        if User.objects.filter(username = username).exists():
            messages.error(request,'Username already exists')
            return redirect('register')
        
        
        if User.objects.filter(email = email).exists():
            messages.error(request,'Username already exists')
            return redirect('register')
        
        
        user = User.objects.create_user(username = username , password = password , email = email)

        Profile.objects.create(
            user = user , 
            role = 'STUDENT',
            roll_number = request.POST.get('roll_number'),
            department = request.POST.get('department'),
            year_of_admission = request.POST.get('year_of_admission')
            )
        
        send_registration_emails(user)
        messages.success(request,'Account created successfuly')
        return redirect('login')

    return render(request,'register.html')   

# ----------------profile view ----------------

@login_required
def profile_view(request):
    if request.method == "POST":
        u_form = UserUpdateForm(request.POST,instance=request.user)
        p_form = ProfileUpdateForm(request.POST,request.FILES,instance=request.user.profile)
        
        if u_form.is_valid and p_form.is_valid():
            
            u_form.save()
            p_form.save()
            print('it is valied')
            messages.success(request,'Profile updated successfully')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile) 

    context = {
        'u_form':u_form,
        'p_form':p_form
    }

    return render(request,'profile.html',context)      
     

@login_required    
def admin_dashboard(request):
    if request.user.profile.role != 'ADMIN':
        return redirect('login')
    return render(request, 'admin_dashboard.html')