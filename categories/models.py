from django.db import models


# Create your models here.

class Categories(models.Model):
    name = models.CharField(max_length=50, verbose_name='نام')
    url = models.CharField(max_length=500, verbose_name='لینک')
    is_active = models.BooleanField(default=False, verbose_name='فعال')

    def __str__(self):
        return self.name
