from django.contrib import admin
from .models import Room, Guest, Booking


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity_adults', 'capacity_children', 'base_price', 'is_active']
    list_filter = ['is_active', 'bed_type']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'created_at']
    search_fields = ['first_name', 'last_name', 'email']
    readonly_fields = ['created_at']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_code', 'guest', 'room', 'check_in', 'check_out', 'status', 'total_price']
    list_filter = ['status', 'check_in', 'room']
    search_fields = ['booking_code', 'guest__first_name', 'guest__last_name', 'guest__email']
    readonly_fields = ['booking_code', 'created_at', 'updated_at', 'nights']
    fieldsets = (
        ('Основна інформація', {
            'fields': ('booking_code', 'room', 'guest', 'status')
        }),
        ('Дати та гості', {
            'fields': ('check_in', 'check_out', 'adults', 'children', 'nights')
        }),
        ('Ціна', {
            'fields': ('total_price',)
        }),
        ('Додатково', {
            'fields': ('notes', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
