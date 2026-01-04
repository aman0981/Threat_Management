from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from apps.accounts.permissions import IsAdmin
from .serializers import EventSerializer
from .services import EventService


class EventCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = EventSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        event = EventService.create_event(serializer.validated_data)

        return Response(
            EventSerializer(event).data,
            status=status.HTTP_201_CREATED
        )
