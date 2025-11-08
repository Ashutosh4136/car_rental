from django.urls import path
from . import views

urlpatterns = [
    path('<slug:car_slug>/add/', views.add_review, name='add_review'),
]
