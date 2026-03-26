from django.contrib import admin
from .models import Tour, Booking

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'price', 'date', 'available_seats', 'is_active')
    list_filter = ('is_active', 'location')
    search_fields = ('title', 'description', 'location')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'tour', 'people_count', 'total_price', 'status', 'booking_date')
    list_filter = ('status', 'booking_date')
    search_fields = ('user__username', 'tour__title', 'contact_phone')