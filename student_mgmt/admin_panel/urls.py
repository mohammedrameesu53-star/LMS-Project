from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="admin_dashboard"),

    path("students/", views.student_management, name="student_management"),
    path("students/block/<int:user_id>/", views.block_student, name="block_student"),
    path("students/activate/<int:user_id>/", views.activate_student, name="activate_student"),
    path("students/delete/<int:user_id>/", views.delete_student, name="delete_student"),

    path("courses/", views.course_management, name="course_management"),
    path("courses/add/", views.add_course, name="add_course"),
    path("courses/edit/<int:pk>/", views.edit_course, name="edit_course"),
    path("courses/delete/<int:pk>/", views.delete_course, name="delete_course"),
]