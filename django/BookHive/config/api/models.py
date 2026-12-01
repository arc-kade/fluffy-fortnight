from django.db import models

# Create your models here.
class Books(models.Model):
    book= models.CharField(max_length=100)
    author=models.CharField(max_length=50,unique=True)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    about=models.TextField()
    is_available=models.BooleanField(default=True)
    date=models.DateField(auto_now_add=True)