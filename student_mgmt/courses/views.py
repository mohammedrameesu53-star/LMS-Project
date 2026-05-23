from django.shortcuts import render,get_object_or_404,redirect
from .models import Course
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# Create your views here.
def course_list(request):
    courses = Course.objects.all()
    return render(request,'course_list.html',{'courses':courses})


def purchase_course(request,course_id):
    if request.user.is_authenticated:
        print(course_id)
        print(request.method)
        course = get_object_or_404(Course,id=course_id)
        student=request.user
        student.profile.department =course.title
        student.profile.save()
        messages.success(request, f"You successfully purchased {course.title} 🎉")
    else:
        messages.error(request, "Login requierd")
        return redirect('login')    
    return redirect('course_list')