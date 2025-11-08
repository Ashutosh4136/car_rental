from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Notification
from django.contrib.auth.decorators import login_required

@login_required
def notification_list(request):
    notifications = request.user.notifications.all().order_by('-created_at')
    return render(request, "notifications/list.html", {"notifications": notifications})


@login_required
def mark_as_read(request, pk):
    notification = Notification.objects.get(id=pk, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect('notifications')
