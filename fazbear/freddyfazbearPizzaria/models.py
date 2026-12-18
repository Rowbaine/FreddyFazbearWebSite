from django.db import models
from django.contrib.auth.models import User


class Animatronic(models.Model):    
    name = models.CharField(max_length=100)
    description = models.TextField()
    health = models.IntegerField(default=100)

    def __str__(self):
        return self.name

