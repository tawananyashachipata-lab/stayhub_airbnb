from django.contrib import admin
from .models import Place, Reservation

@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ['title', 'city', 'price', 'likes', 'image']
    list_filter = ['city']
    search_fields = ['title', 'city']
    readonly_fields = ['likes', 'created_at']
    
@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['name', 'place', 'check_in', 'check_out']
    list_filter = ['check_in', 'check_out']