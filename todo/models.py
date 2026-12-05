from django.db import models
from django.conf import settings
from django.utils import timezone

class Todo(models.Model):
    class Priority(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"

    class Category(models.TextChoices):
        PERSONAL = "personal", "Personal"
        WORK = "work", "Work"
        HEALTH = "health", "Health"
        LEARNING = "learning", "Learning"

    title = models.CharField(max_length=100)
    details = models.TextField()
    date = models.DateTimeField(default=timezone.now)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="todos",
        null=True,
        blank=True,
    )
    priority = models.CharField(max_length=10, choices=Priority.choices, default=Priority.MEDIUM)
    category = models.CharField(max_length=10, choices=Category.choices, default=Category.PERSONAL)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title