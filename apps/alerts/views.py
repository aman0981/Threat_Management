from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend

from apps.accounts.permissions import IsAdmin
from .models import Alert
from .serializers import AlertSerializer
from .services import AlertService



class AlertListViewSet(ReadOnlyModelViewSet):
    queryset = Alert.objects.select_related('event')
    serializer_class = AlertSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'event__severity']


    # def partial_update(self, request, *args, **kwargs):
    #     alert = self.get_object()
    #     status_value = request.data.get('status')

    #     AlertService.update_status(alert, status_value)
    #     return super().partial_update(request, *args, **kwargs)
    
class AlertStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def patch(self, request, pk):
        try:
            alert = Alert.objects.get(pk=pk)
        except Alert.DoesNotExist:
            return Response(
                {"detail": "Alert not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get('status')
        if new_status not in Alert.Status.values:
            return Response(
                {"detail": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        AlertService.update_status(alert, new_status)

        return Response(
            {"message": "Alert status updated successfully"},
            status=status.HTTP_200_OK
        )

