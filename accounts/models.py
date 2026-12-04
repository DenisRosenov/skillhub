from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(
        unique=True,
        verbose_name="Email address"
    )

    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    bio = models.TextField(
        max_length=500,
        blank=True,
        verbose_name="Biography"
    )

    date_of_birth = models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.username