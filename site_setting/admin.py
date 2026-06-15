from django.contrib import admin

from . import models


# Register your models here.

class MenusAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'url',
        'parent',
        'in_footer',
    ]

    list_editable = [
        'parent',
        'in_footer',
    ]


class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = [
        'site_name',
        'site_manager',
        'designer_name',
        'is_active',
    ]

    list_editable = [
        'is_active',
    ]


class FactsAdmin(admin.ModelAdmin):
    list_display = [
        'team_count',
        'support_count',
    ]

    list_editable = [
        'support_count',
    ]


class OurTeamAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'job',
        'phone_number',
        'more_info',
        'is_active',
    ]

    list_editable = [
        'is_active',
    ]


admin.site.register(models.Menus, MenusAdmin)
admin.site.register(models.SiteSettings, SiteSettingsAdmin)
admin.site.register(models.HomeSlider)
admin.site.register(models.AboutUs)
admin.site.register(models.Facts, FactsAdmin)
admin.site.register(models.OurTeam, OurTeamAdmin)
