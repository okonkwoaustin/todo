from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Todo(models.Model):
    """Model a task."""

    title = models.CharField(max_length=100)
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, blank=True, null=True, editable=False
    )
    short_description = models.TextField()
    date_created = models.DateTimeField("Date", auto_now_add=True)
    is_done = models.BooleanField()

    def __str__(self):
        """Return a string representation of the mode."""
        return f"{self.title.lower()}"
    
    class Meta:
        ordering = ["-date_created"]
