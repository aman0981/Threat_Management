from django.db import models
from apps.events.models import Event


class Alert(models.Model):
    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        ACKNOWLEDGED = 'ACK', 'Acknowledged'
        RESOLVED = 'RES', 'Resolved'

    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        related_name='alert'
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.OPEN
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"Alert-{self.id} ({self.status})"
