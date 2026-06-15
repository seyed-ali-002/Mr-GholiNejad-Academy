from django.contrib import admin

from . import models


# Register your models here.

class CategoriesAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'url',
        'is_active',
    ]

    list_editable = [
        'is_active'
    ]


admin.site.register(models.Categories, CategoriesAdmin)
