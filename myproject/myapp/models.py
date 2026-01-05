from django.db import models
from django.contrib.auth.models import User
class Admission(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    COURSE_CHOICES = (
        ('BCA', 'BCA'),
        ('BBA', 'BBA'),
        ('BA', 'BA'),
        ('BSc', 'B.Sc'),
        ('MCA', 'MCA'),
        ('Coaching', 'Coaching Program'),
    )
    student_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)

    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    email = models.EmailField()
    mobile = models.CharField(max_length=15)

    course = models.CharField(max_length=50, choices=COURSE_CHOICES)

    address = models.TextField()

    photo = models.ImageField(null=True)

    applied_at = models.DateTimeField(auto_now_add=True)
    
    userid= models.ForeignKey(User,on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.student_name
        
    
