from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from accounts.views import home_redirect


urlpatterns = [

    # Home page (public)
    path(
        '',
        TemplateView.as_view(template_name='home.html'),
        name='home'
    ),

    # Role-based redirect after login
    path(
        'home-redirect/',
        home_redirect,
        name='home_redirect'
    ),

    # Admin panel
    path(
        'admin/',
        admin.site.urls
    ),

    # Accounts app (login, logout, register)
    path(
        'accounts/',
        include('accounts.urls')
    ),

    # Exams app
    path(
        'exams/',
        include('exams.urls')
    ),

]