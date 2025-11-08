from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings

from .models import Booking

@receiver(post_save, sender=Booking)
def booking_status_notifications(sender, instance, created, **kwargs):
    # Notify user on change
    if created:
        subject = f"Booking #{instance.pk} Created"
        message = f"Your booking for {instance.car} from {instance.pickup_datetime} to {instance.return_datetime} is created and pending confirmation."
    else:
        subject = f"Booking #{instance.pk} Status Update: {instance.get_status_display()}"
        message = f"Booking status changed to {instance.get_status_display()} for {instance.car}."

    try:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [instance.user.email])
    except Exception:
        # Keep silent in demo; log in real app
        pass
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Booking
from notifications.models import Notification

@receiver(post_save, sender=Booking)
def booking_notification(sender, instance, created, **kwargs):
    user = instance.user

    if created:
        Notification.objects.create(
            user=user,
            message=f"Your booking request for {instance.car.name} is submitted."
        )
    else:
        # Status change notifications
        if instance.status == "approved":
            Notification.objects.create(
                user=user,
                message=f"Your booking for {instance.car.name} is approved ✅"
            )
        elif instance.status == "rejected":
            Notification.objects.create(
                user=user,
                message=f"Your booking for {instance.car.name} was rejected ❌"
            )
        elif instance.status == "cancelled":
            Notification.objects.create(
                user=user,
                message=f"Your booking for {instance.car.name} was cancelled 🚫"
            )
