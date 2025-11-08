from django.urls import path
from .views import notification_list, mark_as_read

urlpatterns = [
    path('', notification_list, name="notifications"),
    path('read/<int:pk>/', mark_as_read, name="mark_notification"),
]
