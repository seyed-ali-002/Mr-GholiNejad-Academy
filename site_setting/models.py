from django.db import models

from post.models import Images, Courses


# Create your models here.

class Menus(models.Model):
    name = models.CharField(max_length=120)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    url = models.CharField(max_length=120, null=True, blank=True)
    display_number = models.IntegerField(default=1)
    in_footer = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    def get_url(self):
        if self.url:
            return f'/{self.url}'
        else:
            return '/'

    def get_full_url(self):
        if self.url:
            return self.url
        else:
            return '/'


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=120)
    site_manager = models.CharField(max_length=255, null=True, blank=True)
    site_domain = models.CharField(max_length=255, null=True, blank=True)
    designer_name = models.CharField(max_length=125, null=True, blank=True)
    designer_link = models.TextField(null=True, blank=True)
    manager_phone_number = models.CharField(max_length=20, null=True, blank=True)
    admin_phone_number = models.CharField(max_length=20, null=True, blank=True)
    logo = models.ImageField(null=True, blank=True)
    key_words = models.TextField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    email = models.TextField(null=True, blank=True)
    eitaa_address = models.TextField(null=True, blank=True)
    aparat_address = models.TextField(null=True, blank=True)
    instagram_address = models.TextField(null=True, blank=True)
    bale_address = models.TextField(null=True, blank=True)
    rubika_address = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.site_name

    def keywords_as_list(self):
        return self.key_words.split('+')


class HomeSlider(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField(null=True, blank=True)
    image = models.ForeignKey(Images, on_delete=models.SET_NULL, null=True)
    button_title = models.CharField(max_length=120, null=True, blank=True)
    button_link = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=False)
    display_number = models.IntegerField(default=1)

    def __str__(self):
        return self.title


class OurTeam(models.Model):
    name = models.CharField(max_length=125)
    job = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    image = models.ImageField(upload_to='img/uploads/team', null=True, blank=True)
    more_info = models.TextField(null=True, blank=True)
    eitaa_address = models.TextField(null=True, blank=True)
    email_address = models.TextField(null=True, blank=True)
    instagram_address = models.TextField(null=True, blank=True)
    github_address = models.TextField(null=True, blank=True)
    bale_address = models.TextField(null=True, blank=True)
    rubika_address = models.TextField(null=True, blank=True)
    twitter_address = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Facts(models.Model):
    team_count = models.IntegerField(default=1)
    support_count = models.IntegerField(default=1)


class AboutUs(models.Model):
    text = models.TextField(null=True)

    def __str__(self):
        return self.text
