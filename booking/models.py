from django.db import models

# Create your models here.
from decimal import Decimal
from django.db import models, transaction
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import timedelta
from cars.models import Car

User = settings.AUTH_USER_MODEL

BOOKING_STATUS = (
    ('pending', 'Pending'),        # waiting for payment or admin approval
    ('confirmed', 'Confirmed'),    # payment received / approved
    ('cancelled', 'Cancelled'),
    ('completed', 'Completed'),
)

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='bookings')

    pickup_datetime = models.DateTimeField()
    return_datetime = models.DateTimeField()

    # price calculation
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    price_per_day = models.DecimalField(max_digits=10, decimal_places=2)

    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('0.00'))

    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cancelled_reason = models.TextField(null=True, blank=True)

    # Payment fields (store external payment id)
    payment_provider = models.CharField(max_length=50, null=True, blank=True)
    payment_id = models.CharField(max_length=200, null=True, blank=True)
    is_refunded = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
    def clean(self):
    # Only run validation if both car and datetime fields are set
        if not self.car_id or not self.pickup_datetime or not self.return_datetime:
            return

        # Basic validation
        if self.pickup_datetime >= self.return_datetime:
            raise ValidationError("Return must be after pickup.")

        if self.pickup_datetime < timezone.now():
            raise ValidationError("Pickup must be in the future.")

        # Overlap check
        overlapping = Booking.objects.filter(
            car=self.car,
            status__in=('pending', 'confirmed')
        ).exclude(pk=self.pk).filter(
            pickup_datetime__lt=self.return_datetime,
            return_datetime__gt=self.pickup_datetime
        )

        if overlapping.exists():
            raise ValidationError("This car is not available for the selected time range.")

    def calculate_total(self):
        """
        Calculation policy:
          - If booking duration < 24 hours -> charge by hours (ceil)
          - If >= 24 hours -> charge by full days plus remaining hours charged at hourly rate
        """
        delta = self.return_datetime - self.pickup_datetime
        total_hours = delta.total_seconds() / 3600.0

        # use integer arithmetic carefully
        hours_int = int(total_hours)  # floor
        remaining = total_hours - hours_int

        # charge for fractional hour as full hour
        if remaining > 0:
            hours_int += 1

        if total_hours < 24:
            price = Decimal(hours_int) * self.price_per_hour
        else:
            days = int(total_hours // 24)
            rem_hours = total_hours - (days * 24)
            # ceil remaining hours
            rem_hours_int = int(rem_hours) if rem_hours.is_integer() else int(rem_hours) + 1
            price = (Decimal(days) * self.price_per_day) + (Decimal(rem_hours_int) * self.price_per_hour)

        # example: add taxes or service fee here (placeholder)
        # tax_percent = Decimal('0.05')
        # price = price + (price * tax_percent)
        return price.quantize(Decimal('0.01'))

    def save(self, *args, **kwargs):
    # only access car if it exists
        if self.car_id:  # ✅ safe to use FK id directly
            if not self.price_per_hour or not self.price_per_day:
                self.price_per_hour = self.car.price_per_hour
                self.price_per_day = self.car.price_per_day

        # only calculate total when times are set
        if self.pickup_datetime and self.return_datetime:
            self.total_price = self.calculate_total()

        super().save(*args, **kwargs)
    def booked_dates(self):
        date_list = []
        current = self.start_date
        while current <= self.end_date:
            date_list.append(current.strftime("%Y-%m-%d"))
            current += timedelta(days=1)
        return date_list