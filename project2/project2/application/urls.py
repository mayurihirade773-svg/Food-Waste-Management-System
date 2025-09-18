
from django.contrib import admin
from django.urls import path
from application import views

from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login, name='login'), 
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('donate/', views.donate_food, name='donate'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('contact/', views.contact, name='contact'),
]
