
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    USER_ROLES = (
        ('STUDENT', 'Student'),
        ('LECTURER', 'Lecturer'),
        ('ADMIN', 'Administrator'),
    )

    role = models.CharField(
        max_length=20,
        choices=USER_ROLES,
        default='STUDENT'
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} - {self.role}"
