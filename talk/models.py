from django.db import models

from post.models import Courses, BlogPosts
from user.models import User


# Create your models here.

class ContactUs(models.Model):
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    message = models.TextField()

    def __str__(self):
        return self.message


class CourseWanted(models.Model):
    full_name = models.CharField(max_length=255)
    course_name = models.CharField(max_length=255)
    message = models.TextField()

    def __str__(self):
        return self.message


class Tickets(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    subject = models.CharField(max_length=255, null=True, blank=True)
    message = models.TextField()
    seen = models.BooleanField(default=False, null=True, blank=True)

    # is_closed = models.BooleanField(default=False)

    def __str__(self):
        return self.message


class CourseComments(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=125, null=True, blank=True, verbose_name='نام و نام خانوادگی')
    phone_number = models.CharField(max_length=20, null=True, blank=True, verbose_name='شماره تلفن')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, related_name='course_comments')
    comment = models.TextField(verbose_name='متن نظر')
    seen = models.BooleanField(default=False, null=True, blank=True)
    approved = models.BooleanField(default=False, null=True, blank=True)
    commented_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.approved:
            self.seen = True
        super().save(*args, **kwargs)

    def __str__(self):
        return self.comment


class PostComments(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=125, null=True, blank=True, verbose_name='نام و نام خانوادگی')
    phone_number = models.CharField(max_length=20, null=True, blank=True, verbose_name='شماره تلفن')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    post = models.ForeignKey(BlogPosts, on_delete=models.CASCADE, related_name='post_comments')
    comment = models.TextField(verbose_name='متن نظر')
    seen = models.BooleanField(default=False, null=True, blank=True)
    approved = models.BooleanField(default=False, null=True, blank=True)
    commented_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.approved:
            self.seen = True
        super().save(*args, **kwargs)

    def __str__(self):
        return self.comment


class Testimonials(models.Model):
    full_name = models.CharField(max_length=255)
    course = models.ForeignKey(Courses, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.IntegerField()
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.full_name
