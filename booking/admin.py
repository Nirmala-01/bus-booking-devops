from django.contrib import admin
from .models import Bus, Booking

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('name', 'source', 'destination', 'departure_time', 'price', 'available_seats')
    search_fields = ('name', 'source', 'destination')
    list_filter = ('source', 'destination', 'departure_time')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('passenger_name', 'bus', 'seats_booked', 'total_price', 'status', 'booking_date')
    search_fields = ('passenger_name', 'passenger_email')
    list_filter = ('status', 'booking_date', 'bus')
    readonly_fields = ('booking_date',)
