from django.contrib import admin

from . import models


# Register your models here.

class ContactUsAdmin(admin.ModelAdmin):
    list_display = [
        'full_name',
        'phone_number',
        'message',
    ]


class TicketsAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'parent',
        'subject',
        'message',
        'seen',
    ]

    list_editable = [
        'seen'
    ]


class CourseCommentsAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'name',
        'parent',
        'course',
        'comment',
        'commented_at',
        'seen',
        'approved',
    ]

    list_editable = [
        'seen',
        'approved',
    ]


class PostCommentsAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'name',
        'parent',
        'post',
        'comment',
        'commented_at',
        'seen',
        'approved',
    ]

    list_editable = [
        'seen',
        'approved',
    ]


class CourseWantedAdmin(admin.ModelAdmin):
    list_display = [
        'full_name',
        'course_name',
        'message',
    ]


class TestimonialsAdmin(admin.ModelAdmin):
    list_display = [
        'full_name',
        'course',
        'comment',
        'rating',
        'is_active',
    ]

    list_editable = [
        'is_active',
    ]


admin.site.register(models.ContactUs, ContactUsAdmin)
admin.site.register(models.Tickets, TicketsAdmin)
admin.site.register(models.CourseComments, CourseCommentsAdmin)
admin.site.register(models.PostComments, PostCommentsAdmin)
admin.site.register(models.CourseWanted, CourseWantedAdmin)
admin.site.register(models.Testimonials, TestimonialsAdmin)
