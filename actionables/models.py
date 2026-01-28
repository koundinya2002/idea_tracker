from django.db import models
from ideas.models import Idea
from django.contrib.auth.models import User

class Action(models.Model):
    status_choices = (
        ('ice_box', 'ICE_BOX'),
        ('emergency', 'EMERGENCY'),
        ('in_progress', 'IN_PROGRESS'),
        ('testing', 'TESTING'),
        ('completed', 'COMPLETED')
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Idea, on_delete=models.CASCADE)
    title = models.CharField(blank=False, max_length=50)
    description = models.TextField()
    status = models.CharField(choices=status_choices, default='ice_box')
    created_at = models.DateTimeField(auto_now_add=True)
    expected_due = models.DateTimeField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"({self.id}, {self.author.id}) -- ({self.project.id}, {self.project.owner.id})"
