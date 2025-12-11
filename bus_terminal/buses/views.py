from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q, Count
from .models import Bus, Ruta, Viaje, Conductor, Terminal, Pasajero, Mantenimiento
from .forms import BusForm, RutaForm, ViajeForm, ConductorForm, TerminalForm
import json


class IndexView(TemplateView):
    """Vista principal del dashboard"""
    template_name = 'buses/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_buses'] = Bus.objects.count()
        context['buses_disponibles'] = Bus.objects.filter(estado='disponible').count()
        context['total_rutas'] = Ruta.objects.count()
        context['viajes_hoy'] = Viaje.objects.filter(
            fecha_salida__date=__import__('datetime').datetime.now().date()
        ).count()
        context['total_conductores'] = Conductor.objects.filter(estado='activo').count()
        context['buses_mantenimiento'] = Bus.objects.filter(estado='mantenimiento').count()
        
        # Estadísticas de viajes
        viajes_completados = Viaje.objects.filter(estado='completado').count()
        viajes_activos = Viaje.objects.filter(estado='activo').count()
        viajes_cancelados = Viaje.objects.filter(estado='cancelado').count()
        
        context['viajes_stats'] = {
            'completados': viajes_completados,
            'activos': viajes_activos,
            'cancelados': viajes_cancelados
        }
        
        # Buses por estado
        buses_estado = Bus.objects.values('estado').annotate(count=Count('id'))
        context['buses_estado'] = list(buses_estado)
        
        return context


class BusListView(ListView):
    """Lista de todos los buses"""
    model = Bus
    template_name = 'buses/bus_list.html'
    context_object_name = 'buses'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Bus.objects.select_related('conductor', 'ruta').all()
        search = self.request.GET.get('search', '')
        estado = self.request.GET.get('estado', '')
        
        if search:
            queryset = queryset.filter(
                Q(placa__icontains=search) |
                Q(marca__icontains=search) |
                Q(modelo__icontains=search)
            )
        
        if estado:
            queryset = queryset.filter(estado=estado)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['estado_choices'] = Bus._meta.get_field('estado').choices
        context['search_query'] = self.request.GET.get('search', '')
        return context


class BusDetailView(DetailView):
    """Detalle de un bus específico"""
    model = Bus
    template_name = 'buses/bus_detail.html'
    context_object_name = 'bus'


class RutaListView(ListView):
    """Lista de todas las rutas"""
    model = Ruta
    template_name = 'buses/ruta_list.html'
    context_object_name = 'rutas'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Ruta.objects.select_related('origen', 'destino').all()
        search = self.request.GET.get('search', '')
        
        if search:
            queryset = queryset.filter(
                Q(nombre__icontains=search) |
                Q(origen__nombre__icontains=search) |
                Q(destino__nombre__icontains=search)
            )
        
        return queryset


class ViajeListView(ListView):
    """Lista de viajes"""
    model = Viaje
    template_name = 'buses/viaje_list.html'
    context_object_name = 'viajes'
    paginate_by = 15
    
    def get_queryset(self):
        queryset = Viaje.objects.select_related('bus', 'ruta', 'conductor').all()
        estado = self.request.GET.get('estado', '')
        
        if estado:
            queryset = queryset.filter(estado=estado)
        
        return queryset


class ConductorListView(ListView):
    """Lista de conductores"""
    model = Conductor
    template_name = 'buses/conductor_list.html'
    context_object_name = 'conductores'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Conductor.objects.all()
        search = self.request.GET.get('search', '')
        
        if search:
            queryset = queryset.filter(
                Q(nombres__icontains=search) |
                Q(apellidos__icontains=search) |
                Q(numero_cedula__icontains=search)
            )
        
        return queryset


class TerminalListView(ListView):
    """Lista de terminales"""
    model = Terminal
    template_name = 'buses/terminal_list.html'
    context_object_name = 'terminales'
    
    def get_queryset(self):
        return Terminal.objects.all()
