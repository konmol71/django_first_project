from django.contrib import admin
from .models import (
    Slider,
    Direction,
    Destination,
    DirectionCity,
    DirectionTour,
    DirectionTourDeal,
    DestinationTour,
    Reservation
)

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    pass

class DirectionTourDealInline(admin.TabularInline):
    model = DirectionTourDeal


@admin.register(DirectionTour)
class DirectionTourAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'total_people', 'direction']
    list_display_links = ['id', 'name']
    list_filter = ['created_at', 'direction']
    list_editable = ['price', 'total_people']
    inlines = [DirectionTourDealInline]

@admin.register(DirectionCity)
class DirectionCityAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'created_at', 'direction']
    list_display_links = ['id', 'name']
    list_filter = ['direction', 'created_at']

class SliderAdmin(admin.ModelAdmin):
    list_display = ['id', 'city', 'population', 'territory', 'avg_price', 'created_at']
    list_display_links = ['id', 'city']
    list_filter = ['created_at']


class DirectionAdmin(admin.ModelAdmin):
    list_display = ['id', 'city', 'country', 'population', 'territory', 'avg_price']
    list_display_links = ['id', 'city']
    list_filter = ['country']


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug', 'created_at']
    list_display_links = ['id', 'name']
    list_filter = ['created_at']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(DestinationTour)
class DestinationTourAdmin(admin.ModelAdmin):
    pass

admin.site.register(Slider, SliderAdmin)
admin.site.register(Direction, DirectionAdmin)