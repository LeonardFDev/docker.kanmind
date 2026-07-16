from django.db import models
from django.contrib.auth.models import User

class KanMindUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100)
    email = models.EmailField(max_length=254, unique=True, null=False, blank=False)

    class Meta:
        ordering = ["id"]
        verbose_name = "KanMind User"
        verbose_name_plural = "KanMind Users"
    
    def __str__(self):
        return f"{self.fullname} ({self.id})"

    def delete(self, *args, **kwargs):
        user = self.user
        super().delete(*args, **kwargs)
        user.delete()
