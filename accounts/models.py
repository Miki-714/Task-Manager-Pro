from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Admin can set this to True to "Soft Delete" a user
    is_archived = models.BooleanField(default=False)

    def __str__(self):
        return self.username