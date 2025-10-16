from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    """ ROLE = (
        ('creator', 'creator'),
        ('subscriber', 'subscriber')
    )

    role = models.fields.CharField(choices=ROLE) """
    pass




