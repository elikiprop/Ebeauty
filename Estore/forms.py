from django import forms
from .models import OrderDelivery

class OrderForm(forms.ModelForm):
    class Meta:
        model = OrderDelivery
        fields = ['full_name', 'delivery_location', 'phone_number', 'latitude', 'longitude', 'delivery_fee']
        widgets = {
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
            'delivery_fee': forms.HiddenInput(),
        }
