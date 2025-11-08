from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Review
from .forms import ReviewForm
from cars.models import Car
from django.contrib.auth.decorators import login_required

@login_required
def add_review(request, car_slug):
    car = get_object_or_404(Car, slug=car_slug)

    try:
        existing_review = Review.objects.get(user=request.user, car=car)
        form = ReviewForm(instance=existing_review)
    except Review.DoesNotExist:
        existing_review = None
        form = ReviewForm()

    if request.method == "POST":
        form = ReviewForm(request.POST, instance=existing_review)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.car = car
            review.save()
            return redirect('car_detail', slug=car_slug)

    return render(request, "reviews/add_review.html", {"form": form, "car": car})
