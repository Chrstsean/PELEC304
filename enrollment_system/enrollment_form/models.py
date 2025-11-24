# models.py
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    student_number = models.CharField(max_length=20, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

# Automatically create a Profile when a new User is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# Automatically save the Profile when the User is saved
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    try:
        instance.profile.save()
    except Profile.DoesNotExist:
        Profile.objects.create(user=instance)


# from django.db import models
# from django.contrib.auth.models import User

# class Courses(models.Model):
#     description = models.CharField(max_length=100)
#     department_head = models.CharField(max_length=100)
#     unit = models.IntegerField()
#     course_name = models.CharField(max_length=100)
#     school_year = models.IntegerField()

#     def __str__(self):
#         return f"{self.course_name} ({self.school_year})"

# class Family(models.Model):
#     Father_name = models.CharField(max_length=100)
#     Mother_name = models.CharField(max_length=100)
#     Guardian = models.CharField(max_length=100)
#     Occupation = models.CharField(max_length=100)
#     Address = models.CharField(max_length=100)

#     def __str__(self):
#         return f"{self.Father_name} ({self.Mother_name})"

# class Requirements(models.Model):
#     Nsa = models.IntegerField()
#     Psa = models.CharField(max_length=100)
#     Grades = models.IntegerField()
#     form137 = models.IntegerField()
#     valid_id = models.IntegerField()
#     student = models.OneToOneField(User, on_delete=models.CASCADE)  # ForeignKey to User

#     def __str__(self):
#         return f"{self.Grades} ({self.valid_id})"

# class Educational_bg(models.Model):
#     Primary_educ = models.CharField(max_length=100)
#     Secondary_educ = models.CharField(max_length=100)
#     Tertiary_educ = models.CharField(max_length=100)
#     Years = models.IntegerField()
#     Address = models.CharField(max_length=100)

#     def __str__(self):
#         return f"{self.Address} ({self.Years})"

# class Student(models.Model):
#     Phone_no = models.IntegerField()
#     Email = models.EmailField()
#     Address = models.CharField(max_length=255)
#     Student_id = models.IntegerField()
#     LRN = models.IntegerField()

#     def __str__(self):
#         return f"{self.Email} ({self.Student_id})"
