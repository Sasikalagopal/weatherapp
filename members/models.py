from django.db import models

class City(models.Model):
    name = models.CharField(max_length=255,unique=True)

    def __str__(self): #show the actual city name on the dashboard
        return self.name



# Create your models here.
