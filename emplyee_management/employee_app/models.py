from django.db import models

class Employee(models.Model):
    name=models.CharField(max_length=200)
    age=models.PositiveIntegerField()
    email=models.EmailField(unique=True)
    department=models.CharField(max_length=100)
    state=models.CharField(max_length=50)

    def __str__(self):
        return self.name