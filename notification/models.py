from django.db import models

from post.models import Images


# Create your models here.

class Alerts(models.Model):
    title = models.CharField(max_length=255)
    link = models.TextField(null=True)
    text = models.TextField()
    expire_date = models.DateTimeField(null=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Banners(models.Model):
    title = models.CharField(max_length=255)
    url = models.TextField(null=True)
    text = models.TextField(null=True)
    image = models.ForeignKey(Images, on_delete=models.SET_NULL, null=True)
    expire_date = models.DateTimeField(null=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.title

