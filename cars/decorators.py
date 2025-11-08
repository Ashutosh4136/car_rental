from django.shortcuts import redirect
from django.contrib import messages

def dealer_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and hasattr(request.user, 'userprofile') and request.user.userprofile.role == 'staff':
            return view_func(request, *args, **kwargs)
        messages.error(request, "You must be a dealer to access this page.")
        return redirect("dashboard")
    return wrapper
