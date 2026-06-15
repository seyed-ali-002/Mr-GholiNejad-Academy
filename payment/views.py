import datetime
import json

import requests
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.generic import TemplateView

from payment.models import Order, OrderDetail
# from payment.models import Order, OrderDetail
from post.models import Courses
from user.models import User

if settings.SANDBOX:
    sandbox = 'sandbox'
else:
    sandbox = 'www'

ZP_API_REQUEST = f"https://{sandbox}.zarinpal.com/pg/rest/WebGate/PaymentRequest.json"
ZP_API_VERIFY = f"https://{sandbox}.zarinpal.com/pg/rest/WebGate/PaymentVerification.json"
ZP_API_STARTPAY = f"https://{sandbox}.zarinpal.com/pg/StartPay/"

phone = '09900105929'  # Optional

CallbackURL = 'http://127.0.0.1:8000/verify-payment/'


@login_required
def send_request(request):
    current_order, created = Order.objects.get_or_create(is_paid=False, user_id=request.user.id)
    if created is not True:
        amount = current_order.calculate_total_price()

        desc = 'دوره ها : '
        for detail in current_order.orderdetail_set.all():
            desc += f'{str(detail.course.title)} / '

        description = desc
        user = User.objects.filter(id=request.user.id).first()
        mobile = user.phone

        data = {
            "MerchantID": settings.MERCHANT,
            "CURRENCY": "IRT",
            "Amount": amount,
            "Description": description,
            "Phone": phone,
            "MOBILE": mobile,
            "CallbackURL": CallbackURL,
        }
        data = json.dumps(data)
        headers = {'content-type': 'application/json', 'content-length': str(len(data))}
        try:
            response = requests.post(url=ZP_API_REQUEST, data=data, headers=headers, timeout=10)
            if response.status_code == 200:
                response = response.json()
                if response['Status'] == 100:
                    return redirect(ZP_API_STARTPAY + str(response['Authority']))
                else:
                    if amount == 0 and current_order.orderdetail_set.all():
                        return redirect(reverse('user-profile-basket'))

            return redirect(reverse('user-profile-basket'))

        except requests.exceptions.Timeout:
            return redirect('status-payment-cancel')

        except requests.exceptions.ConnectionError:
            return redirect('status-payment-cancel')
    else:
        return redirect(reverse('user-profile-basket'))


@method_decorator(login_required, name='dispatch')
class VerifyRequest(View):
    def get(self, request, *args, **kwargs):
        current_order, created = Order.objects.get_or_create(is_paid=False, user_id=request.user.id)
        if created is not True:
            amount = current_order.calculate_total_price()
            authority = request.GET['Authority']
            data = {
                "MerchantID": settings.MERCHANT,
                "Amount": amount,
                "Authority": authority,
            }
            data = json.dumps(data)
            headers = {'content-type': 'application/json', 'content-length': str(len(data))}
            response = requests.post(ZP_API_VERIFY, data=data, headers=headers)
            print(response)

            if response.status_code == 200:
                response = response.json()

                if response['Status'] == 100:
                    current_order.is_paid = True
                    current_order.payment_date = datetime.datetime.today()

                    for detail in current_order.orderdetail_set.all():
                        detail.course.students.add(request.user.id)
                        detail.trans_token = response['RefID']
                        detail.log = 'success'
                        detail.description = f'دوره‌ی {detail.course.title} به مبلغ {detail.course.price} در تاریخ {current_order.payment_date} خریداری شد'
                        detail.save()

                    current_order.save()
                    return redirect('status-payment')

                else:
                    for detail in current_order.orderdetail_set.all():
                        detail.trans_token = response['RefID']
                        detail.log = 'error'
                        detail.description = f'خرید دوره‌ی {detail.course.title} به مبلغ {detail.course.price} در تاریخ {current_order.payment_date} با خطا مواجه شد'
                        detail.save()
                    return redirect('status-payment')

            for detail in current_order.orderdetail_set.all():
                detail.trans_token = response['RefID']
                detail.log = 'canceled'
                detail.description = f'خرید دوره‌ی {detail.course.title} به مبلغ {detail.course.price} در تاریخ {current_order.payment_date} لغو شد'
                detail.save()
            return redirect('status-payment')

        else:
            return redirect(reverse('user-profile-basket'))


@method_decorator(login_required, name='dispatch')
class PaymentStatus(TemplateView):
    template_name = 'payment/payment-status.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_order'] = Order.objects.filter(user_id=self.request.user.id).prefetch_related().first()
        return context


@method_decorator(login_required, name='dispatch')
class PaymentStatusCancel(TemplateView):
    template_name = 'payment/payment-status-cancel.html'


@login_required
def add_product_to_order(request: HttpRequest):
    course_id = int(request.GET.get('course_id'))
    course = Courses.objects.filter(id=course_id, started_at__lte=datetime.datetime.today()).first()
    if course is not None:
        current_order, created = Order.objects.get_or_create(is_paid=False, user_id=request.user.id)
        current_order_detail = current_order.orderdetail_set.filter(course_id=course_id).first()
        if course.price == 0:
            print('free')
            user = User.objects.get(id=request.user.id)
            course.students.add(user)
            current_order.is_paid = True
            current_order.payment_date = datetime.datetime.now()
            current_order.save()
        else:
            if current_order_detail is None:
                new_detail = OrderDetail(order_id=current_order.id, course_id=course_id)
                new_detail.save()
                print('new')

        return redirect(reverse('user-profile-basket'))

    else:
        return redirect(request.path)


@login_required
def delete_order(request: HttpRequest):
    current_order, created = Order.objects.get_or_create(is_paid=False, user_id=request.user.id)
    current_order.delete()
    return redirect(reverse('user-profile-basket'))
