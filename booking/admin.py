from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'car', 'user', 'pickup_datetime', 'return_datetime', 'status', 'total_price')
    list_filter = ('status', 'car')
    search_fields = ('user__username', 'car__name', 'payment_id')
    actions = ['mark_confirmed', 'mark_completed', 'mark_cancelled']

    def mark_confirmed(self, request, queryset):
        updated = queryset.update(status='confirmed')
        self.message_user(request, f"{updated} booking(s) marked confirmed.")
    mark_confirmed.short_description = "Mark selected bookings as Confirmed"

    def mark_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f"{updated} booking(s) marked completed.")
    mark_completed.short_description = "Mark selected bookings as Completed"

    def mark_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f"{updated} booking(s) marked cancelled.")
    mark_cancelled.short_description = "Mark selected bookings as Cancelled"
