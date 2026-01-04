from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import AlertListViewSet, AlertStatusUpdateView

router = DefaultRouter()
router.register(r'', AlertListViewSet, basename='alerts')

urlpatterns = router.urls + [
    path('<int:pk>/status/', AlertStatusUpdateView.as_view(), name='alert-status-update'),
]
