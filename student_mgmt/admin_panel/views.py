from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from courses.models import Course
from .decorators import admin_required
from .forms import CourseForm


@login_required
@admin_required
def dashboard(request):
    total_students = User.objects.filter(profile__role="STUDENT").count()
    total_courses = Course.objects.count()

    context = {
        "total_students": total_students,
        "total_courses": total_courses
    }
    return render(request, "admn_dashboard.html", context)


@login_required
@admin_required
def student_management(request):
    students = User.objects.filter(profile__role="STUDENT")
    return render(request, "admn_student.html", {"students": students})


@login_required
@admin_required
def block_student(request, user_id):
    student = get_object_or_404(User, id=user_id)
    student.is_active = False
    student.save()
    return redirect("student_management")


@login_required
@admin_required
def activate_student(request, user_id):
    student = get_object_or_404(User, id=user_id)
    student.is_active = True
    student.save()
    return redirect("student_management")


@login_required
@admin_required
def delete_student(request, user_id):
    student = get_object_or_404(User, id=user_id)
    student.delete()
    return redirect("student_management")


@login_required
@admin_required
def course_management(request):
    courses = Course.objects.all()
    return render(request, "admn_course.html", {"courses": courses})


@login_required
@admin_required
def add_course(request):
    form = CourseForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("course_management")
    return render(request, "course_form.html", {"form": form})


@login_required
@admin_required
def edit_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    form = CourseForm(request.POST or None, request.FILES or None, instance=course)
    
    if form.is_valid():
        print("is valid")
        form.save()
        return redirect("course_management")
    print(form.errors)
    return render(request, "course_form.html", {"form": form})


@login_required
@admin_required
def delete_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    course.delete()
    return redirect("course_management")