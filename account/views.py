from django.shortcuts import render, redirect
from django.db import transaction
from .forms import SellerRegistrationForm

# seller registration view
def seller_register(request):
    if request.method == 'POST':
        form = SellerRegistrationForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                form.save()
                return redirect('registration_success')
    else:
        form = SellerRegistrationForm()
    return render(request, 'account/seller_register.html', {'form': form})

def registration_success(request):
    return render(request, 'account/registration_success.html')
