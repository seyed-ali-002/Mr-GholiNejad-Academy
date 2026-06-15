from ckeditor.fields import RichTextField
from django.db import models

from categories.models import Categories
from user.models import User


class Images(models.Model):
    name = models.CharField(max_length=255, unique=True, blank=True)
    image = models.ImageField(upload_to='img/uploads/')

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.name is None:
            self.name = self.image.name
        super().save(*args, **kwargs)


class Videos(models.Model):
    name = models.CharField(max_length=255, unique=True)
    url = models.TextField(null=True, blank=True)
    video = models.FileField(upload_to='video/uploads', null=True, blank=True)
    thumbnail = models.ForeignKey(Images, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if self.video:
            self.url = self.video.url
        super().save(*args, **kwargs)


class BlogPosts(models.Model):
    title = models.CharField(max_length=300, verbose_name='تیتر پست')
    slug = models.SlugField(max_length=450, blank=True, null=True, allow_unicode=True, verbose_name='اسلاگ فیلد')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='نویسنده')
    category = models.ForeignKey(Categories, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='دسته بندی')
    images = models.ManyToManyField(Images, blank=True, verbose_name='تصاویر')
    summary = models.CharField(max_length=145, null=True, blank=True, verbose_name='خلاصه')
    body = models.TextField(verbose_name='متن پست')
    videos = models.ManyToManyField(Videos, blank=True, verbose_name='ویدیو')
    views = models.PositiveIntegerField(default=0, blank=True, verbose_name='تعداد بازدید')
    published = models.BooleanField(default=False, verbose_name='منتشر شده')
    published_at = models.DateTimeField(verbose_name='تاریخ انتشار')

    def persian_slugify(self, url_slug):
        url_slug = url_slug.replace(" ", "-")
        url_slug = url_slug.replace(",", "-")
        url_slug = url_slug.replace("(", "-")
        url_slug = url_slug.replace(")", "")
        url_slug = url_slug.replace("؟", "")
        url_slug = url_slug.replace("?", "")
        url_slug = url_slug.replace("!", "")
        return url_slug

    def __get__(self, *args, **kwargs):
        self.views += 1

    def save(self, *args, **kwargs):
        if self.slug is None:
            self.slug = self.persian_slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


level_choices = [
    ("مقدماتی", "مقدماتی"),
    ("متوسط", "متوسط"),
    ("پیشرفته", "پیشرفته")
]


class Courses(models.Model):
    title = models.CharField(max_length=300, verbose_name='نام دوره')
    price = models.IntegerField(default=0, verbose_name='قیمت دوره')
    discount_percent = models.IntegerField(default=0, verbose_name='درصد تخفیف')
    discounted_price = models.IntegerField(default=0, verbose_name='قیمت پس از تخفیف')
    slug = models.SlugField(max_length=450, blank=True, null=True, allow_unicode=True, verbose_name='اسلاگ دوره')
    teacher = models.CharField(max_length=255, null=True, blank=True, verbose_name='مدرس')
    category = models.ForeignKey(Categories, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='دسته بندی')
    images = models.ManyToManyField(Images, blank=True, verbose_name='تصاویر دوره')
    description = RichTextField(null=True, blank=True, verbose_name='توضیحات دوره')
    videos = models.ManyToManyField(Videos, blank=True, verbose_name='ویدیوهای دوره')
    students = models.ManyToManyField(User, blank=True, verbose_name='دانشجویان')
    total_number_of_students = models.IntegerField(default=1000, verbose_name='حداکثر تعداد دانشجویان دوره')
    level = models.CharField(default='مقدماتی', max_length=50, choices=level_choices, null=True,
                             verbose_name='سطح دوره')
    started_at = models.DateTimeField(verbose_name='تاریخ شروع دوره')

    def persian_slugify(self, url_slug):
        url_slug = url_slug.replace(" ", "-")
        url_slug = url_slug.replace(",", "-")
        url_slug = url_slug.replace("(", "-")
        url_slug = url_slug.replace(")", "")
        url_slug = url_slug.replace("؟", "")
        url_slug = url_slug.replace("?", "")
        url_slug = url_slug.replace("!", "")
        return url_slug

    def discount_price(self):
        price = self.price
        percent = self.discount_percent
        new_price = price - (price * percent / 100)
        return new_price

    def save(self, *args, **kwargs):
        if self.slug is None:
            self.slug = self.persian_slugify(self.title)
        self.discounted_price = self.discount_price()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
