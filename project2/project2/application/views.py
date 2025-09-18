from django.shortcuts import render
from django.shortcuts import render, redirect
from .forms import FoodDonationForm
from .models import FoodDonation
from django.shortcuts import render
from application.models import enquiry_table
from django.contrib import messages
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.

def login(request):
    return render(request, 'login.html')

def home(request):
    return render(request,'home.html')

def dashboard(request):
    donations = FoodDonation.objects.all().order_by('-donated_on')

    # Stats for cards
    total_donations = donations.count()
    total_quantity = sum(d.quantity for d in donations)
    total_donors = donations.values('donor_name').distinct().count()

    return render(request, 'dashboard.html', {
        'donations': donations,
        'total_donations': total_donations,
        'total_quantity': total_quantity,
        'total_donors': total_donors
    })


def contact(request):
     if request.method=='POST':
          a=request.POST.get('name')
          b=request.POST.get('email')
          c=request.POST.get('phone')
          d=request.POST.get('message')

          info = enquiry_table(name = a,email=b,phone=c,message=d)
          info.save()

          messages.success(request,'enquiry form has been sent successfully..')
     
     return render(request, 'contact.html')

def donate_food(request):
    food_items = [
        {'name': 'Chapati & Bhaji', 'image': 'images/chapati.jpeg'},
        {'name': 'Dal Rice', 'image': 'images/dalrice.jpeg'},
        {'name': 'Poha', 'image': 'images/poha.jpeg'},
        {'name': 'Idli', 'image': 'images/idli.jpeg'},
        {'name': 'Fruits', 'image': 'images/fruits.jpeg'},
        {'name': 'Vegetables', 'image': 'images/vegitables.jpeg'},
        {'name': 'Cooked Rice', 'image': 'images/rice.jpg'},
        {'name': 'Vegetable Curry', 'image': 'images/curry.jpg'},
        {'name': 'Bread Loaf', 'image': 'images/bread.jpg'},
        {'name': 'Fruits Basket', 'image': 'images/fruit.jpg'},
        {'name': 'Pasta', 'image': 'images/pasta.jpg'},
        {'name': 'Salad Box', 'image': 'images/salad.jpg'},
        {'name': 'Milk Packets', 'image': 'images/milk.jpg'},
        {'name': 'Biscuits Pack', 'image': 'images/biscuits.jpg'},
        {'name': 'Chapati Stack', 'image': 'images/chapatis.jpg'},
        {'name': 'Cake Slices', 'image': 'images/cake.jpeg'},

    ]

    if request.method == 'POST':
        form = FoodDonationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'thankyou.html')  # ✅ Make sure this template exists
    else:
        form = FoodDonationForm()

    return render(request, 'donate.html', {
        'form': form,
        'food_items': food_items
    })
 
def thankyou(request):
    return render(request, 'thankyou.html')
