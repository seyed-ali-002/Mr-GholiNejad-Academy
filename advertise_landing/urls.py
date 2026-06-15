from django.urls import path

from . import views

urlpatterns = [
    path('fast-income', views.AdvertiseLanding.as_view(), name='ad-fast-income'),
]
