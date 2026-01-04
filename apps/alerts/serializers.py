from rest_framework import serializers
from .models import Alert


class AlertSerializer(serializers.ModelSerializer):
    event_id = serializers.IntegerField(source='event.id', read_only=True)
    severity = serializers.CharField(
        source='event.severity',
        read_only=True
    )

    class Meta:
        model = Alert
        fields = (
            'id',
            'event_id',
            'severity',
            'status',
            'created_at',
        )
        read_only_fields = ('id', 'event_id', 'severity', 'created_at')
