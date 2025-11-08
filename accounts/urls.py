from django.urls import path
from .views import register, login_view, logout_view, profile_view,dashboard,edit_profile

urlpatterns = [
    path('register/', register, name="register"),
    path('login/', login_view, name="login"),
    path('logout/', logout_view, name="logout"),
    path('profile/', profile_view, name="profile"),
    path('dashboard/', dashboard, name="dashboard"),
    path("profile/edit/", edit_profile, name="edit_profile"),

]
