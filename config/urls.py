
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('apps.accounts.urls'), name='accounts'),
    path('api/events/', include('apps.events.urls'), name='events'),
    path('api/alerts/', include('apps.alerts.urls'), name='alerts')
]
