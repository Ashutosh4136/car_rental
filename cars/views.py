from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Car, CarCategory
from .forms import CarFilterForm,CarCreateForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CarCreateForm
from .models import Car
from django.db.models import Count, Avg

def car_list(request):
    cars = Car.objects.filter(availability=True)
    cars = cars.annotate(
        review_count=Count('reviews'),
        avg_rating=Avg('reviews__rating')
    )
    form = CarFilterForm(request.GET)
    # images = CarImage.objects.filter(car=cars.name)

    if form.is_valid():
        if form.cleaned_data['category']:
            cars = cars.filter(category=form.cleaned_data['category'])
        if form.cleaned_data['transmission']:
            cars = cars.filter(transmission=form.cleaned_data['transmission'])
        if form.cleaned_data['fuel_type']:
            cars = cars.filter(fuel_type=form.cleaned_data['fuel_type'])
        if form.cleaned_data.get('seats'):
            cars = cars.filter(seats=form.cleaned_data['seats'])

    return render(request, "cars/car_list.html", {"cars": cars, "form": form ,})


def car_detail(request, slug):
    car = get_object_or_404(Car, slug=slug)
    images = car.images.all()
    return render(request, "cars/car_detail.html", {"car": car, "images": images})



@login_required
def add_car(request):
    # Only dealer can access
    if not hasattr(request.user, 'userprofile') or request.user.userprofile.role != 'dealer':
        messages.error(request, "Only Dealers can add cars.")
        return redirect('cars:car_list')

    if request.method == "POST":
        form = CarCreateForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            print("car")
            car.owner = request.user  # if Car model has owner field
            car.save()
            messages.success(request, "Car added successfully!")
            return redirect('car_list')
        else:
            print("❌ Form Errors:", form.errors)
    else:
        form = CarCreateForm()

    return render(request, "cars/add_car.html", {"form": form})
