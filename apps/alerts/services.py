from .models import Alert


class AlertService:
    @staticmethod
    def create_alert(event):
        return Alert.objects.create(event=event)

    @staticmethod
    def update_status(alert, status):
        alert.status = status
        alert.save(update_fields=['status'])
        return alert
