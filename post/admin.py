from django.contrib import admin

from . import models


# Register your models here.

class BlogPostsAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'author',
        'summary',
        'category',
        'views',
        'published_at',
    ]


class CoursesAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'teacher',
        'category',
        'price',
        'started_at',
    ]


class ImagesAdmin(admin.ModelAdmin):
    list_display = [
        'name',
    ]


class VideosAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'url',
        'thumbnail',
    ]


admin.site.register(models.Images, ImagesAdmin)
admin.site.register(models.Videos, VideosAdmin)
admin.site.register(models.BlogPosts, BlogPostsAdmin)
admin.site.register(models.Courses, CoursesAdmin)
