from django.urls import path

from . import views

urlpatterns = [
    path('new-request', views.NewAdminRequestView.as_view(), name="new-admin-request"),
    path('requests', views.AdminRequestsView.as_view(), name="admin-requests"),
    path('requests/<pk>', views.AdminRequestView.as_view(), name="admin-request"),
]
