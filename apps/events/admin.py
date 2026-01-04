from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('source_name', 'event_type', 'severity', 'created_at')
    list_filter = ('severity', 'event_type')
    search_fields = ('source_name',)
