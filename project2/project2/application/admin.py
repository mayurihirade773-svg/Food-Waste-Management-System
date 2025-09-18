
# Register your models here.
from django.contrib import admin
from .models import FoodDonation
from .models import enquiry_table

admin.site.register(FoodDonation)
admin.site.register(enquiry_table)