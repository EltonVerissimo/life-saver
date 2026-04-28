from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=200)
    creation_date = models.DateTimeField("creation date")

    def __str__(self):
        return f"Title: {self.title} | Description: {self.description}"
