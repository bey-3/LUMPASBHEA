from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    age = models.IntegerField(null=True, blank=True)
    phone_number = models.CharField(max_length=11, null=True, blank=True)

    # 0 = Not specified, 1 = Male, 2 = Female
    GENDER_CHOICES = (
        (0, 'Not Specified'),
        (1, 'Male'),
        (2, 'Female'),
    )
    gender = models.PositiveIntegerField(choices=GENDER_CHOICES, default=0)

    def __str__(self):
        return self.username
