from django.db import models

# Create your models here.

from django.db import models
from django.utils.text import slugify
from django.core.validators import FileExtensionValidator


# Car Category Model
class CarCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


# Car Model
FUEL_CHOICES = (
    ('petrol', 'Petrol'),
    ('diesel', 'Diesel'),
    ('electric', 'Electric'),
    ('hybrid', 'Hybrid'),
    ('cng','CNG'),
)

TRANSMISSION_CHOICES = (
    ('manual', 'Manual'),
    ('automatic', 'Automatic'),
)

class Car(models.Model):
    category = models.ForeignKey(CarCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    image = models.ImageField(upload_to="cars/", null=True, blank=True)
    seats = models.IntegerField(default=4)
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES)
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES)
    mileage = models.FloatField(help_text="KMPL / kWh")

    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2)

    availability = models.BooleanField(default=True)

    description = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.brand}-{self.name}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.brand} {self.name}"


# Car Images
class CarImage(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to='cars/', default='cars/default.jpg')
    # image = models.ImageField(upload_to="cars/", blank=True, null=True)

    def __str__(self):
        return f"Image for {self.car.name}"

