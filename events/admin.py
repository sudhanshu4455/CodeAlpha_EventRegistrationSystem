from django.contrib import admin
from .models import Event, Registration
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title","venue","event_date","capacity")
    search_fields = ("title","venue")
    list_filter = ("event_date",)
@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user","event","registered_at")
    search_fields = ("user__username","event__title")
