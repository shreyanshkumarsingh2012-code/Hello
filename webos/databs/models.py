#from enum import unique

from django.db import models
# Create your models here.
class Users(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length = 30)
    password = models.CharField(max_length=100)

class Person(models.Model):
     first_name = models.CharField(max_length=100)
     last_name = models.CharField(max_length=100)

    