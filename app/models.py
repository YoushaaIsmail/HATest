from django.db import models

# Create your models here.
class Reply(models.Model):
    name=models.CharField(max_length=200)
    state=models.BooleanField(null=True) 
    Des=models.TextField()
