from django.contrib import admin
from .models import Studentsignup
class StudentsignupAdmin(admin.ModelAdmin):
    data = {'name','universityid','email','password','degree'}
admin.site.register(Studentsignup, StudentsignupAdmin)


# Register your models here.
