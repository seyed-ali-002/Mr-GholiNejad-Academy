from django.urls import path

from . import views

urlpatterns = [
    path('', views.IndexView.as_view(), name='home-page'),
    path('404-not-found', views.NotFoundErrorView.as_view(), name='404-not-found'),
    path('index', views.IndexView.as_view(), name='index-page'),
    path('home', views.IndexView.as_view()),
    path('new-project', views.new_project, name='new-project'),
]
