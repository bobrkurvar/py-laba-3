from django.db import models

# Create your models here.

class Card(models.Model):
    id = models.IntegerField(primary_key=True)
    color = models.CharField()
    value = models.IntegerField()

    def __str__(self):
        return f"{self.color} - {self.value}"