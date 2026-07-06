from django.utils import timezone
from django.db import models

from auth_app.models import UserProfile


class Board(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="owner_boards")
    title = models.CharField(max_length=200)
    members = models.ManyToManyField(UserProfile, related_name="members_boards")


class Task(models.Model):
    STATUS_CHOICES = [
        ("to-do", "to-do"),
        ("in-progress", "in-progress"),
        ("review", "review"),
        ("done", "done"),
    ]

    PRIORITY_CHOICES = [
        ("low", "low"),
        ("medium", "medium"),
        ("high", "high"),
    ]

    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="No description")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="to-do")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="medium")
    due_date = models.DateField()


class Comment(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="Comments")
    created_at = models.DateTimeField(default=timezone.now)
    content = models.TextField()

