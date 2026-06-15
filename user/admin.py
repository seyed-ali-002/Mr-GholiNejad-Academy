from django.contrib import admin

from . import models


# Register your models here.

class UserAdmin(admin.ModelAdmin):
    list_display = [
        'first_name',
        'last_name',
        'phone',
        'permission',
    ]

    list_editable = [
        'permission'
    ]


admin.site.register(models.User, UserAdmin)
