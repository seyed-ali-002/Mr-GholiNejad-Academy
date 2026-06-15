from django.contrib import admin

from . import models


# Register your models here.

class AdminRequestsAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'company_name',
        'price',
        'approved_date',
        'is_active',
    ]

    list_editable = [
        'is_active'
    ]


admin.site.register(models.AdminRequests, AdminRequestsAdmin)
