from django.urls import path
from .views import (
    BusListView, BusDetailView, RutaListView, ViajeListView, 
    ConductorListView, TerminalListView
)

app_name = 'buses'

urlpatterns = [
    path('buses/', BusListView.as_view(), name='bus_list'),
    path('buses/<int:pk>/', BusDetailView.as_view(), name='bus_detail'),
    path('rutas/', RutaListView.as_view(), name='ruta_list'),
    path('viajes/', ViajeListView.as_view(), name='viaje_list'),
    path('conductores/', ConductorListView.as_view(), name='conductor_list'),
    path('terminales/', TerminalListView.as_view(), name='terminal_list'),
]
