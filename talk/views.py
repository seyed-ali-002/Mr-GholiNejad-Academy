# Create your views here.
from django.http import HttpResponse, HttpRequest
from django.views.generic import ListView, TemplateView

from site_setting.models import HomeSlider, SiteSettings
from talk.forms import ContactForm, CourseWantedForm, TicketForm
from talk.models import Testimonials, ContactUs, CourseWanted, Tickets
from user.models import User


class TestimonialsListView(ListView):
    template_name = 'talk/testimonials.html'
    model = Testimonials
    context_object_name = 'testimonials'
    queryset = Testimonials.objects.filter(is_active=True)[0:12]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['slider'] = HomeSlider.objects.filter(is_active=True)
        return context


class ContactUsView(TemplateView):
    template_name = 'talk/contact-us.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_settings'] = SiteSettings.objects.filter(is_active=True)
        context['contact_form'] = ContactForm()
        return context


class CourseWantedView(TemplateView):
    template_name = 'talk/request-course.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['wanted_form'] = CourseWantedForm()
        return context


class TicketView(TemplateView):
    template_name = 'talk/ticket.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['user'] = User.objects.filter(is_active=True, id=self.request.user.id)
            context['admin'] = User.objects.filter(is_active=True, phone__iexact='09900105929')
            context['tickets'] = Tickets.objects.filter(user_id=self.request.user.id)
            context['ticket_form'] = TicketForm()

        return context


def new_contact_us(request: HttpRequest):
    contact = request.POST.get('contact')
    contact_name = request.POST.get('contact_name')
    contact_phone_number = request.POST.get('contact_phone_number')

    new_contact = ContactUs(full_name=contact_name, message=contact, phone_number=contact_phone_number)
    new_contact.save()

    return HttpResponse('ok')


def new_course_wanted(request: HttpRequest):
    message = request.POST.get('text')
    course_name = request.POST.get('course_name')
    full_name = request.POST.get('full_name')

    new_contact = CourseWanted(full_name=full_name, message=message, course_name=course_name)
    new_contact.save()

    return HttpResponse('ok')


def new_ticket(request: HttpRequest):
    if request.user.is_authenticated:
        message = request.POST.get('message')
        subject = request.POST.get('subject')
        parent_id = request.POST.get('parent_id')
        user_id = request.user.id

        new_contact = Tickets(user_id=user_id, message=message, subject=subject, parent_id=parent_id)
        new_contact.save()

    return HttpResponse('ok')
