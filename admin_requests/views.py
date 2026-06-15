import random

from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView

from .models import AdminRequests


# Create your views here.

class NewAdminRequestView(CreateView):
    template_name = 'admin_requests/new-admin-request.html'
    model = AdminRequests
    fields = ['title', 'description', 'working_time', 'company_name', 'company_link', 'price', 'contact']

    success_url = reverse_lazy('admin-requests')


class AdminRequestsView(ListView):
    template_name = 'admin_requests/admin-requests.html'
    model = AdminRequests
    context_object_name = 'requests'

    queryset = AdminRequests.objects.filter(is_active=True).order_by('-approved_date', '-price')

    paginate_by = 12


class AdminRequestView(DetailView):
    template_name = 'admin_requests/admin-request.html'
    model = AdminRequests
    context_object_name = 'admin_request'

    def get_context_data(self, **kwargs):
        admin_requests = list(AdminRequests.objects.filter(is_active=True))
        admin_random_requests = random.sample(admin_requests, 3)
        context = super().get_context_data(**kwargs)
        context['random_requests'] = admin_random_requests
        return context
