from django.db import transaction
from .models import Event
from apps.alerts.services import AlertService
import logging
logger = logging.getLogger(__name__)

class EventService:
    @staticmethod
    @transaction.atomic
    def create_event(validated_data):
        event = Event.objects.create(**validated_data)
        logger.info("Event object got created")
        if event.severity in (Event.Severity.HIGH, Event.Severity.CRITICAL):
            AlertService.create_alert(event)
            logger.info(f"Alert created for {event.source_name}")

        return event
