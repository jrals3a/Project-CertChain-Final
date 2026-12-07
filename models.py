from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """A student/graduate who owns credentials. Adds the school they attend."""

    institution = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.username
