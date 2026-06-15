from django.db import models

from post.models import Courses
from user.models import User


# Create your models here.

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='کاربر')
    is_paid = models.BooleanField(verbose_name='نهایی شده')
    payment_date = models.DateField(null=True, blank=True, verbose_name='تاریخ پرداخت')

    def __str__(self):
        return str(self.user)

    def calculate_total_price(self):
        total_amount = 0
        if self.is_paid:
            for order_detail in self.orderdetail_set.all():
                total_amount += order_detail.final_price
        else:
            for order_detail in self.orderdetail_set.all():
                total_amount += order_detail.course.price
        return total_amount

    class Meta:
        verbose_name = 'سبد خرید'
        verbose_name_plural = 'سبدهای خرید کاربران'


class OrderDetail(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='سبد خرید')
    course = models.ForeignKey(Courses, on_delete=models.CASCADE, verbose_name='محصول')
    trans_token = models.CharField(max_length=500, null=True, blank=True, verbose_name='کد پیگیری')
    description = models.TextField(null=True, blank=True, verbose_name='توضیحات')
    final_price = models.IntegerField(null=True, blank=True, verbose_name='قیمت نهایی تکی محصول')
    create_date = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ساخت')
    log = models.TextField(default='پرداخت نشده')

    def __str__(self):
        return str(self.order)

    def save(self, *args, **kwargs):
        self.final_price = self.course.price
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'جزییات سبد خرید'
        verbose_name_plural = 'لیست جزییات سبدهای خرید'
