from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    
    ROLE_CHOICES = (('ADMIN','Admin'),('STUDENT','Student'))

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='STUDENT')

    image = models.ImageField(upload_to='profile_pics/',blank=True,null=True)

    roll_number = models.CharField(max_length=20,blank=True,null=True)
    department = models.CharField(max_length=100,blank=True,null=True)
    year_of_admission = models.CharField(max_length=100,blank=True,null=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    
