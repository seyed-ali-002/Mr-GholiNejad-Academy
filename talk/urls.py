from django.urls import path

from . import views

urlpatterns = [
    path('testimonials', views.TestimonialsListView.as_view(), name='testimonials'),
    path('contact-us', views.ContactUsView.as_view(), name='contact-us'),
    path('request-course', views.CourseWantedView.as_view(), name='request-course'),
    path('tickets', views.TicketView.as_view(), name='tickets'),
    path('new-contact-us', views.new_contact_us),
    path('new-course-wanted', views.new_course_wanted),
    path('new-ticket', views.new_ticket),
]
