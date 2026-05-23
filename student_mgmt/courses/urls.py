from django.urls import path
from . import views
urlpatterns=[
    path('course_list/',views.course_list,name='course_list'),
    path('purchase/<int:course_id>/', views.purchase_course, name='purchase_course'),
]