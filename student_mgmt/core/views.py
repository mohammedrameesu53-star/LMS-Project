from django.shortcuts import render,redirect

# Create your views here.
def home(request):
    return render(request,'home.html')
    

def about_page(request):
    return render(request,'about.html')