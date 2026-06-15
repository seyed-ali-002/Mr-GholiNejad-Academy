from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

user_permissions = [
    ("user", "user"),
    ("admin", "admin"),
    ("marketer", "marketer")
]


class User(AbstractUser):
    phone = models.CharField(max_length=20, unique=True, verbose_name='شماره تلفن')
    profile = models.ImageField(upload_to='img/uploads/user/profiles/', default='img/default-user-image.png', null=True,
                                blank=True, verbose_name='تصویر پروفایل')
    permission = models.CharField(max_length=50, choices=user_permissions, default='user', verbose_name='دسترسی')
    username = None
    email = None

    USERNAME_FIELD = "phone"

    def __str__(self):
        return self.get_full_name()
