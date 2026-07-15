from django.db import models

# Create your models here.
class CustomUser(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

def __str__(self):
    return self.email