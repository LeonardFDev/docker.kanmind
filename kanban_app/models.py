from django.utils import timezone
from django.db import models
from django.db.models.signals import pre_delete
from django.dispatch import receiver

from auth_app.models import UserProfile


class Board(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="owner_boards")
    title = models.CharField(max_length=200)
    members = models.ManyToManyField(UserProfile, related_name="members_boards")


class Task(models.Model):
    class Status(models.TextChoices):
        TO_DO = "to-do", "To do"
        IN_PROGRESS = "in-progress", "In Progress"
        REVIEW = "review", "Review"
        DONE = "done", "Done"
    
    class Priority(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"

    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="No description")
    status = models.CharField(max_length=20, choices=Status.choices, default="to-do")
    priority = models.CharField(max_length=20, choices=Priority.choices, default="medium")
    assignee = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name="assignee_tasks")
    reviewer = models.ForeignKey(UserProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name="reviewer_tasks")
    due_date = models.DateField()
    taks_creator = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="tasks")


class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name="comments")
    created_at = models.DateTimeField(default=timezone.now)
    content = models.TextField()

    class Meta:
        ordering = ["created_at"]


@receiver(pre_delete, sender=UserProfile)
def before_delete(sender, instance, **kwargs):

    for task in Task.objects.filter(assignee=instance):
        task.assignee_id = task.board.owner_id
        task.save(update_fields=["assignee"])
    
    for task in Task.objects.filter(reviewer=instance):
        task.reviewer_id = task.board.owner_id
        task.save(update_fields=["reviewer"])