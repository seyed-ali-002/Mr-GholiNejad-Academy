from django.contrib import admin
from . import models

# Register your models here.

class AlertsAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'expire_date',
        'is_active',
    ]

    list_editable = [
        'is_active'
    ]


class BannersAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'url',
        'expire_date',
        'is_active',
    ]

    list_editable = [
        'is_active'
    ]


admin.site.register(models.Alerts, AlertsAdmin)
admin.site.register(models.Banners, BannersAdmin)
