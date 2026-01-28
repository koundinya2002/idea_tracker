from django.db import models
from django.contrib.auth.models import User

class Idea(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(blank=False, max_length=50)
    documentation = models.TextField(blank=False)
    start_date = models.DateTimeField (auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.id} -- {self.owner.username}"
    