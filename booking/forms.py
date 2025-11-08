from django import forms
from .models import Booking
from django.utils import timezone

DURATION_TYPE = (
    ("hour", "Hourly"),
    ("day", "Daily"),
)

class BookingCreateForm(forms.ModelForm):
    pickup_datetime = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))
    return_datetime = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}))

    class Meta:
        model = Booking
        fields = ['pickup_datetime', 'return_datetime']

    def clean(self):
        cleaned = super().clean()
        pickup = cleaned.get('pickup_datetime')
        ret = cleaned.get('return_datetime')

        if pickup and ret:
            if pickup >= ret:
                raise forms.ValidationError("Return must be after pickup.")
            if pickup < timezone.now():
                raise forms.ValidationError("Pickup must be in the future.")
        return cleaned
