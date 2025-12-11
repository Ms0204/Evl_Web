from django.contrib import admin
from .models import Terminal, Ruta, Bus, Conductor, Viaje, Pasajero, Mantenimiento


@admin.register(Terminal)
class TerminalAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'ciudad', 'telefono', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'ciudad', 'fecha_creacion']
    search_fields = ['nombre', 'ciudad', 'direccion']
    fieldsets = (
        ('Información General', {
            'fields': ('nombre', 'ciudad', 'direccion')
        }),
        ('Contacto', {
            'fields': ('telefono', 'email')
        }),
        ('Operaciones', {
            'fields': ('capacidad', 'activo')
        }),
    )


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'origen', 'destino', 'distancia_km', 'precio_base', 'estado']
    list_filter = ['estado', 'fecha_creacion']
    search_fields = ['nombre', 'origen__nombre', 'destino__nombre']
    fieldsets = (
        ('Información de Ruta', {
            'fields': ('nombre', 'descripcion')
        }),
        ('Ubicaciones', {
            'fields': ('origen', 'destino')
        }),
        ('Detalles Técnicos', {
            'fields': ('distancia_km', 'duracion_horas')
        }),
        ('Precios y Estado', {
            'fields': ('precio_base', 'estado')
        }),
    )


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ['placa', 'tipo', 'marca', 'estado', 'capacidad_pasajeros', 'conductor_asignado']
    list_filter = ['estado', 'tipo', 'fecha_creacion']
    search_fields = ['placa', 'marca', 'modelo']
    fieldsets = (
        ('Identificación', {
            'fields': ('placa', 'tipo')
        }),
        ('Especificaciones', {
            'fields': ('marca', 'modelo', 'anio_fabricacion', 'capacidad_pasajeros')
        }),
        ('Operaciones', {
            'fields': ('estado', 'conductor_asignado', 'ruta', 'km_actual')
        }),
        ('Mantenimiento', {
            'fields': ('fecha_ultimo_mantenimiento',)
        }),
    )


@admin.register(Conductor)
class ConductorAdmin(admin.ModelAdmin):
    list_display = ['numero_cedula', 'nombres', 'apellidos', 'numero_licencia', 'estado']
    list_filter = ['estado', 'fecha_ingreso']
    search_fields = ['nombres', 'apellidos', 'numero_cedula', 'numero_licencia']
    fieldsets = (
        ('Identificación', {
            'fields': ('numero_cedula', 'nombres', 'apellidos')
        }),
        ('Licencia de Conducción', {
            'fields': ('numero_licencia', 'fecha_vencimiento_licencia')
        }),
        ('Contacto', {
            'fields': ('telefono', 'email')
        }),
        ('Estado y Documentación', {
            'fields': ('estado', 'fecha_ingreso', 'foto')
        }),
    )


@admin.register(Viaje)
class ViajeAdmin(admin.ModelAdmin):
    list_display = ['id', 'bus', 'ruta', 'conductor', 'fecha_salida', 'estado']
    list_filter = ['estado', 'fecha_salida']
    search_fields = ['bus__placa', 'ruta__nombre']
    fieldsets = (
        ('Información del Viaje', {
            'fields': ('bus', 'ruta', 'conductor')
        }),
        ('Horarios', {
            'fields': ('fecha_salida', 'fecha_llegada_estimada', 'fecha_llegada_real')
        }),
        ('Pasajeros y Precios', {
            'fields': ('pasajeros_confirmados', 'precio_final')
        }),
        ('Detalles', {
            'fields': ('estado', 'observaciones')
        }),
    )


@admin.register(Pasajero)
class PasajeroAdmin(admin.ModelAdmin):
    list_display = ['numero_documento', 'nombres', 'apellidos', 'viaje', 'asiento']
    list_filter = ['tipo_documento', 'fecha_registro']
    search_fields = ['nombres', 'apellidos', 'numero_documento']


@admin.register(Mantenimiento)
class MantenimientoAdmin(admin.ModelAdmin):
    list_display = ['bus', 'tipo', 'fecha_inicio', 'fecha_fin', 'costo']
    list_filter = ['tipo', 'fecha_inicio']
    search_fields = ['bus__placa']
    fieldsets = (
        ('Información del Bus', {
            'fields': ('bus',)
        }),
        ('Tipo de Mantenimiento', {
            'fields': ('tipo', 'descripcion')
        }),
        ('Fechas', {
            'fields': ('fecha_inicio', 'fecha_fin')
        }),
        ('Costos', {
            'fields': ('costo', 'observaciones')
        }),
    )
