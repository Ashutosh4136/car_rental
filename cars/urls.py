from django.urls import path
from .views import car_list, car_detail,add_car

urlpatterns = [
    path('', car_list, name="car_list"),
    path("add/", add_car, name="add_car"),
    path('<slug:slug>/', car_detail, name="car_detail"),

]
