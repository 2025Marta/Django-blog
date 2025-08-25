from django.db import models
from django.utils import timezone

class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    createdat = models.DateTimeField()
    updatedat =models.DateTimeField()
    is_published =models.BooleanField()

def str(self):
    return self.title 

# Create your models here.
