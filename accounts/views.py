from django.conf import settings
from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegisterForm, LoginForm, UserProfileForm, AddressForm
from .models import Address,UserProfile
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserProfileForm, AddressForm
from booking.models import Booking
from reviews.models import Review 



def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        user_type = request.POST.get("user_type")  # customer / dealer

        # ✅ Validation
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        # ✅ Create User
        user = User.objects.create_user(username=username, email=email, password=password)

        # ✅ Assign role in profile (signals already creates profile)
        profile = UserProfile.objects.get(user=user)
        profile.user_type = user_type
        profile.save()

        # ✅ Login and redirect
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("home")   # redirect to homepage

    return render(request, "accounts/register.html")





@login_required
def edit_profile(request):
    profile = request.user.userprofile
    address, created = Address.objects.get_or_create(user=request.user)

    if request.method == "POST":
        # save user fields manually
        request.user.first_name = request.POST.get("first_name")
        request.user.last_name = request.POST.get("last_name")
        request.user.email = request.POST.get("email")
        request.user.save()

        profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        address_form = AddressForm(request.POST, instance=address)

        if profile_form.is_valid() and address_form.is_valid():

            profile_form.save()

            address_obj = address_form.save(commit=False)
            address_obj.user = request.user  # ✅ ensure user is assigned
            address_obj.save()

            messages.success(request, "Profile updated successfully!")
            return redirect("profile")

        else:
            messages.error(request, "Please correct the errors below.")

    else:
        profile_form = UserProfileForm(instance=profile)
        address_form = AddressForm(instance=address)

    context = {
        "profile_form": profile_form,
        "address_form": address_form
    }

    return render(request, "accounts/edit_profile.html", context)



def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('profile')
    else:
        form = LoginForm()
    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect('login')




@login_required
def profile_view(request):
    profile = request.user.userprofile
    address = Address.objects.filter(user=request.user).first()  # ✅ correct fetching

    if request.method == "POST":
        p_form = UserProfileForm(request.POST, request.FILES, instance=profile)
        a_form = AddressForm(request.POST, instance=address)

        if p_form.is_valid() and a_form.is_valid():
            p_form.save()

            addr = a_form.save(commit=False)
            addr.user = request.user  # ✅ ensure address is linked to user
            addr.save()

            messages.success(request, "Profile updated")
            return redirect('profile')
    else:
        p_form = UserProfileForm(instance=profile)
        a_form = AddressForm(instance=address)

    return render(request, "accounts/profile.html", {
        "p_form": p_form,
        "a_form": a_form,
        "address": address,  # ✅ send to template
    })


    
@login_required
def dashboard(request):
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)
    addresses = Address.objects.filter(user=request.user)
    bookings = Booking.objects.filter(user=user).order_by("-created_at")
    total_bookings = bookings.count()
    completed_rentals = bookings.filter(status="Completed").count()
    upcoming_rentals = bookings.filter(status="Approved").count()
    
    reviews_count = Review.objects.filter(user=user).count() if "reviews" in settings.INSTALLED_APPS else 0

    kyc_done = all([
        profile.phone,
        profile.driving_license,
        profile.id_proof,
        # profile.address
    ])

    context = {
        "profile": profile,
        "total_bookings": total_bookings,
        "completed_rentals": completed_rentals,
        "upcoming_rentals": upcoming_rentals,
        "reviews_count": reviews_count,
        "kyc_done": kyc_done,
        "addresses":addresses,
        "recent_bookings": bookings[:5],
    }

    return render(request, "accounts/dashboard.html", context)

