from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, SellerProfile


class SellerRegistrationForm(UserCreationForm):
    # SellerProfile ke fields
    name = forms.CharField(max_length=100)
    shop_name = forms.CharField(max_length=255)
    gst_number = forms.CharField(max_length=20, required=False)
    address = forms.CharField(widget=forms.Textarea)
    email = forms.EmailField()
    mobile_number = forms.CharField(max_length=10)
    country = forms.CharField(max_length=100)
    state = forms.CharField(max_length=100)
    city = forms.CharField(max_length=100)

    class Meta:
        model = CustomUser
        fields = ['username', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = CustomUser.Role.Seller
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            SellerProfile.objects.create(
                user=user,
                name=self.cleaned_data['name'],
                shop_name=self.cleaned_data['shop_name'],
                gst_number=self.cleaned_data['gst_number'],
                address=self.cleaned_data['address'],
                email=self.cleaned_data['email'],
                mobile_number=self.cleaned_data['mobile_number'],
                country=self.cleaned_data['country'],
                state=self.cleaned_data['state'],
                city=self.cleaned_data['city'],
            )
        return user