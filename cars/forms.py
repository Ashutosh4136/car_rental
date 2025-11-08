from django import forms
from .models import Car, CarCategory

class CarFilterForm(forms.Form):
    category = forms.ModelChoiceField(
        queryset=CarCategory.objects.all(), required=False
    )
    transmission = forms.ChoiceField(
        choices=[('', 'Any')] + list(Car._meta.get_field('transmission').choices),
        required=False
    )
    fuel_type = forms.ChoiceField(
        choices=[('', 'Any')] + list(Car._meta.get_field('fuel_type').choices),
        required=False
    )
    seats = forms.IntegerField(required=False)
from django import forms
from .models import Car

class CarCreateForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['category', 'name', 'brand', 'image',
                  'transmission', 'fuel_type', 'seats',
                  'price_per_day', 'description','mileage', 'price_per_hour']

        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
