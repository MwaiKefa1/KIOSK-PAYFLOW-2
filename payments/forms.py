from django import forms
from .models import WaterPayment
import re


class PaymentForm(forms.Form):
    phone = forms.CharField(
        max_length=12,
        min_length=12,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': '254712345678',
            'id': 'phone',
            'pattern': '254[0-9]{9}',
        }),
        help_text='Enter phone number starting with 254'
    )
    liters = forms.DecimalField(
        min_value=1,
        max_value=1000,
        decimal_places=1,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Enter liters (e.g. 20)',
            'id': 'liters',
            'min': '1',
            'max': '1000',
            'step': '0.5',
        }),
        help_text='Enter amount of water in liters (1-1000)'
    )

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        
        if not phone:
            raise forms.ValidationError('Phone number is required')
        
        phone = re.sub(r'\D', '', phone)
        
        if not phone.startswith('254'):
            raise forms.ValidationError('Phone number must start with 254')
        
        if len(phone) != 12:
            raise forms.ValidationError('Phone number must be 12 digits (254XXXXXXXXX)')
        
        return phone

    def clean_liters(self):
        liters = self.cleaned_data.get('liters')
        
        if not liters:
            raise forms.ValidationError('Liters amount is required')
        
        if liters < 1:
            raise forms.ValidationError('Minimum order is 1 liter')
        
        if liters > 1000:
            raise forms.ValidationError('Maximum order is 1000 liters')
        
        return liters
