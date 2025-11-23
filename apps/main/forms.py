from django import forms

from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['username', 'phone_number', 'number_of_guests', 'check_in', 'destination']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'Name',
                'placeholder': 'Ex. John Smith'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'Number',
                'placeholder': '+xxxxx'
            }),
            'number_of_guests': forms.NumberInput(attrs={
                'class': 'Number'
            }),
            'check_in': forms.DateInput(attrs={
                'class': 'date',
                'type': 'date'
            }),
            'destination': forms.Select(attrs={
                'class': 'form-select'
            })
        }