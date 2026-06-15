from django.contrib import admin

from . import models


# Register your models here.

class OrderAdmin(admin.ModelAdmin):
    list_display = [
        'user',
        'payment_date',
        'is_paid',
    ]


class OrderDetailAdmin(admin.ModelAdmin):
    list_display = [
        'order',
        'course',
        'final_price',
        'trans_token',
        'create_date',
        'log',
    ]


admin.site.register(models.Order, OrderAdmin)
admin.site.register(models.OrderDetail, OrderDetailAdmin)
