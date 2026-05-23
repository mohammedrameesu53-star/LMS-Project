from django.db import models

# Create your models here.

class Course(models.Model):
    title = models.CharField(max_length=200)
    discription = models.TextField()
    price = models.DecimalField(max_digits=8,decimal_places=2)
    image = models.ImageField(upload_to='courses/',blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title