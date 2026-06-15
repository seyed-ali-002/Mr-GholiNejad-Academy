from django.urls import path

from . import views

urlpatterns = [
    path('request-payment/', views.send_request, name='request-payment'),
    path('verify-payment/', views.VerifyRequest.as_view(), name='verify-payment'),
    path('status-payment-cancel', views.PaymentStatusCancel.as_view(), name='status-payment-cancel'),
    path('status-payment', views.PaymentStatus.as_view(), name='status-payment'),
    path('order/add-to-order', views.add_product_to_order, name='add-to-order'),
    path('order/delete-order', views.delete_order, name='delete-order'),
]
