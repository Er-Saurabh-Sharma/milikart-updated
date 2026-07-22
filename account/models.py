from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        Admin = 'ADMIN', 'Admin'
        Seller = 'SELLER', 'Seller'
    role = models.CharField(max_length=100,choices=Role.choices, default=Role.Seller)

class SellerProfile(models.Model):
    user = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    shop_name = models.CharField(max_length=100)
    gst_number = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField()
    is_approved = models.BooleanField(default=True)
    latitude = models.CharField(max_length=100)
    longitude = models.CharField(max_length=100)
    email = models.EmailField()
    mobile_number = models.CharField(max_length=10)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
