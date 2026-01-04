from django.db import models


class Event(models.Model):
    class EventType(models.TextChoices):
        INTRUSION = 'INTRUSION', 'Intrusion'
        MALWARE = 'MALWARE', 'Malware'
        ANOMALY = 'ANOMALY', 'Anomaly'

    class Severity(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'

    source_name = models.CharField(max_length=100)
    event_type = models.CharField(max_length=20, choices=EventType.choices, default=EventType.ANOMALY)
    severity = models.CharField(max_length=20, choices=Severity.choices, default=Severity.LOW)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('accounts.user', on_delete=models.SET_NULL, blank=True, null=True, related_name='event_created_by')
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        indexes = [
            models.Index(fields=['severity']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return f"{self.source_name} - {self.severity}"
