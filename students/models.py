from django.db import models
class Student(models.Model): 
    fullname = models.CharField(max_length=100)  # Họ tên
    student_code = models.CharField(max_length=20) # Mã sinh viên
    birthday = models.DateField()                # Ngày sinh

    def __str__(self):
        return self.fullname
# Create your models here.
