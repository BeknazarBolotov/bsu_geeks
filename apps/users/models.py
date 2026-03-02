from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.common.models import BaseModel

class User(AbstractUser, BaseModel):
    ROLE_CHOICES = [
        ('Admin', 'Admin'),
        ('Editor', 'Editor'),
        ('Moderator', 'Moderator'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Editor')

    def __str__(self):
        return f"{self.username} ({self.role})"
