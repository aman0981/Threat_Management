from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.ModelSerializer):
    
    def validate_event_type(self, value):
        return value.upper()

    def validate_severity(self, value):
        return value.upper()
    class Meta:
        model = Event
        fields = (
            'source_name',
            'event_type',
            'severity',
            'description',
            'created_at',
        )
        read_only_fields = ('id', 'created_at')
