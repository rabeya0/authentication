from django.db import models
from django.contrib.auth.models import AbstractUser

class Coustomuser(AbstractUser):
    USER_TYPE=[
        ('student','Student'),
        ('teacher','Teacher'),
    ]

    username = models.CharField(max_length=150, unique=True)
    user_type=models.CharField(choices=USER_TYPE,max_length=10,null=True)

    def __str__(self):
        return self.username
