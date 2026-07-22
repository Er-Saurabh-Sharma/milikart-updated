from django.urls import path
from . import views

urlpatterns = [
    path('register/seller', views.seller_register, name='seller_register'),
    path('registration_successful', views.registration_success, name='registration_success')
]