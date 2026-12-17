# pyright: reportMissingModuleSource=false
from django.db import models


class Studentsignup(models.Model):
    name = models.CharField(max_length=100)
    universityid = models.CharField(max_length=100,unique=True)
    email = models.EmailField(max_length=100, primary_key=True)
    password = models.CharField(max_length=100)
    degree = models.CharField(max_length=100)



# Create your models here.
