import datetime

from django.shortcuts import redirect
from django.views.generic import TemplateView
from django.views.generic.edit import FormMixin

from categories.models import Categories
from post.models import Courses, BlogPosts
from site_setting.models import SiteSettings, Menus, AboutUs, HomeSlider, OurTeam, Facts
from talk.forms import ContactForm
from talk.models import Testimonials

# Create your views here.

site_settings = SiteSettings.objects.filter(is_active=True)
menus = Menus.objects.filter(display_number__gt=0).order_by('display_number')
about_us = AboutUs.objects.first()


class NotFoundErrorView(TemplateView):
    template_name = '404.html'


class IndexView(FormMixin, TemplateView):
    template_name = 'index/index.html'

    form_class = ContactForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['slider'] = HomeSlider.objects.filter(is_active=True).order_by('display_number')
        context['team'] = OurTeam.objects.filter(is_active=True)
        context['testimonials'] = Testimonials.objects.filter(is_active=True)
        context['facts'] = Facts.objects.first()
        context['about_us'] = about_us
        context['site_settings'] = site_settings
        context['categories'] = Categories.objects.filter(is_active=True)
        context['posts'] = BlogPosts.objects.order_by('-published_at', '-views').filter(
            published_at__lte=datetime.datetime.today())[:6]
        context['courses'] = Courses.objects.order_by('-started_at').filter(
            started_at__lte=datetime.datetime.today())[:6]
        context['contact_form'] = ContactForm()
        return context


class MetaTagsPartialView(TemplateView):
    template_name = 'layout/meta-tags-partial.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = site_settings
        return context


class HeaderPartialView(TemplateView):
    template_name = 'layout/header-partial.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = site_settings
        context['menus'] = menus
        return context


class FooterPartialView(TemplateView):
    template_name = 'layout/footer-partial.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = site_settings
        context['menus'] = menus
        context['about_us'] = about_us
        return context


def new_project(request):
    return redirect('https://zil.ink/seyed_ali_web')
