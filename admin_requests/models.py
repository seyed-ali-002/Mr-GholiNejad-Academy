import datetime

from django.db import models

# Create your models here.

price_choices = [
    ('ماهیانه 1 میلیون تومن', 'ماهیانه 1 میلیون تومن'),
    ('ماهیانه بین 1 تا 3 میلیون تومن', 'ماهیانه بین 1 تا 3 میلیون تومن'),
    ('ماهیانه بین 3 تا 7 میلیون تومن', 'ماهیانه بین 3 تا 7 میلیون تومن'),
    ('ماهیانه بین 7 تا 10 میلیون تومن', 'ماهیانه بین 7 تا 10 میلیون تومن'),
    ('ماهیانه بیش از 10 میلیون تومن', 'ماهیانه بیش از 10 میلیون تومن'),
]
working_time_choices = [
    ('2 ساعت در روز', '2 ساعت در روز'),
    ('2 تا 4 ساعت در روز', '2 تا 4 ساعت در روز'),
    ('4 تا 6 ساعت در روز', '4 تا 6 ساعت در روز'),
    ('6 تا 8 ساعت در روز', '6 تا 8 ساعت در روز'),
    ('بیش از 8 ساعت در روز', 'بیش از 8 ساعت در روز'),
]


class AdminRequests(models.Model):
    title = models.CharField(max_length=255, verbose_name='عنوان')
    description = models.TextField(verbose_name='توضیحات')
    working_time = models.CharField(max_length=300, choices=working_time_choices, default='2 ساعت در روز',
                                    verbose_name='ساعات کاری')
    company_name = models.CharField(max_length=400, verbose_name='نام شرکت یا مجموعه')
    company_link = models.TextField(null=True, blank=True, verbose_name='لینک کانال یا پیج')
    contact = models.TextField(verbose_name='راه ارتباطی مثل شماره تماس')
    price = models.CharField(max_length=300, choices=price_choices, default='ماهیانه 1 میلیون تومن',
                             verbose_name='حقوق')
    approved_date = models.DateField(null=True, blank=True, verbose_name='تاریخ ثبت')
    is_active = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if self.is_active and self.approved_date is None:
            self.approved_date = datetime.datetime.now()
        super().save(*args, **kwargs)
