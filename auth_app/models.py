from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user_id = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True, null=False, blank=False)
