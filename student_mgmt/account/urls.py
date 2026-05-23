from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.register_view,name='register'),
    path('loginpage/',views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('profile/',views.profile_view,name='profile'),

    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),    

]