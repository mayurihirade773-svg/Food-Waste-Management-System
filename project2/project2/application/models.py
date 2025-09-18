from django.db import models
from django.db import models
from django.contrib.auth.models import User



class FoodDonation(models.Model):
    donor_name = models.CharField(max_length=100)
    food_type = models.CharField(max_length=100)
    quantity = models.IntegerField(help_text="Quantity in kg")
    contact = models.CharField(max_length=15)
    address = models.TextField()
    donated_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.donor_name} donated {self.quantity}kg of {self.food_type}"
    
class enquiry_table(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    phone = models.CharField(max_length=10)
    message = models.TextField()

    def __str__(self):
        return self.name
    