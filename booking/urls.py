from django.urls import path
from . import views

urlpatterns = [
    path('create/<slug:car_slug>/', views.booking_create, name='booking_create'),
    path("payment/<int:pk>/", views.payment_view, name="payment"),
    path("success/<int:pk>/", views.booking_success, name="booking_success"),
    path("invoice/<int:pk>/", views.invoice_view, name="booking_invoice"),
    path("checkout/<int:car_id>/", views.checkout_view, name="checkout"),
]
