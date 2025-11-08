from decimal import Decimal
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.urls import reverse
from django.http import HttpResponse, JsonResponse
from django.conf import settings
from django.contrib import messages
from cars.models import Car
from .models import Booking
from .forms import BookingCreateForm
from datetime import datetime



def booking_create(request, car_slug):
    car = get_object_or_404(Car, slug=car_slug)

    if request.method == "POST":
        form = BookingCreateForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.car = car

            booking.pickup_datetime = form.cleaned_data['pickup_datetime']
            booking.dropoff_datetime = form.cleaned_data['return_datetime']

            booking.total_days = (booking.return_datetime - booking.pickup_datetime).days
            booking.price_per_day = car.price_per_day
            booking.total_price = booking.total_days * booking.price_per_day

            booking.save()
            return redirect("booking_success", pk=booking.pk)
    else:
        form = BookingCreateForm()

    return render(request, "booking/booking_create.html", {"form": form, "car": car})


from django.shortcuts import render, redirect, get_object_or_404

def payment_view(request, pk):
    booking = get_object_or_404(Booking, id=pk)

    if request.method == "POST":
        booking.status = "Confirmed"
        booking.save()
        return redirect("booking_success", pk=booking.id)

    return render(request, "booking/payment.html", {"booking": booking})


def booking_success(request, pk):
    booking = get_object_or_404(Booking, id=pk)
    return render(request, "booking/booking_success.html", {"booking": booking})


def invoice_view(request, pk):
    booking = get_object_or_404(Booking, id=pk)
    return render(request, "booking/invoice.html", {"booking": booking})

@login_required
def checkout_view(request, car_id):
    car = get_object_or_404(Car, id=car_id)

    # Fetch dates passed from previous booking step (GET or POST)
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    # Calculate days and total amount
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
        total_days = (end - start).days
        total_amount = total_days * car.price_per_day
    except:
        total_days = 0
        total_amount = car.price_per_day

    if request.method == "POST":
        payment_method = request.POST.get("payment_method")
        
        # Create a booking
        booking = Booking.objects.create(
            user=request.user,
            car=car,
            start_date=start,
            end_date=end,
            total_amount=total_amount,
            payment_method=payment_method,
            status="Pending"
        )
        messages.success(request, "Booking confirmed! Redirecting to success page.")
        return redirect("booking_success", booking_id=booking.id)

    context = {
        "car": car,
        "start_date": start_date,
        "end_date": end_date,
        "total_days": total_days,
        "total_amount": total_amount,
    }
    return render(request, "cars/checkout.html", context)
