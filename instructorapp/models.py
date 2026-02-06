from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save

# Create your models here.
class User(AbstractUser):
    role=models.CharField(max_length=100,default="student")

    def __str__(self):
        return self.username


class InstructorProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="instructor")
    profile_pic=models.ImageField(upload_to="profile_pic",null=True,blank=True,default="profile_pic/default.jpg")
    expertise=models.CharField(max_length=100,null=True,blank=True)


    def __str__(self):
        return self.user.username
    


    def create_profile(sender,instance,created,**kwargs):
        if created and instance.role=="instructor":
            InstructorProfile.objects.create(user=instance)


    post_save.connect(create_profile,User)

