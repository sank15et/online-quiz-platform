from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='student',   # ✅ Default role is student
    )

    def save(self, *args, **kwargs):

        # ✅ Prevent anyone from becoming admin via registration
        if not self.pk and self.role == "admin":
            raise ValueError("Admin cannot be created via registration")

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.role})"