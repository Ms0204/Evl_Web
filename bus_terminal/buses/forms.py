from django import forms
from .models import Bus, Ruta, Viaje, Conductor, Terminal


class TerminalForm(forms.ModelForm):
    class Meta:
        model = Terminal
        fields = ['nombre', 'ciudad', 'direccion', 'telefono', 'email', 'capacidad', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la terminal'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ciudad'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección completa'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'capacidad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Capacidad'}),
            'activo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class BusForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = ['placa', 'tipo', 'capacidad_pasajeros', 'marca', 'modelo', 'anio_fabricacion', 
                  'estado', 'conductor_asignado', 'ruta', 'km_actual', 'fecha_ultimo_mantenimiento']
        widgets = {
            'placa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Placa del bus'}),
            'tipo': forms.Select(attrs={'class': 'form-control'}),
            'capacidad_pasajeros': forms.NumberInput(attrs={'class': 'form-control'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Marca'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Modelo'}),
            'anio_fabricacion': forms.NumberInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'conductor_asignado': forms.Select(attrs={'class': 'form-control'}),
            'ruta': forms.Select(attrs={'class': 'form-control'}),
            'km_actual': forms.NumberInput(attrs={'class': 'form-control'}),
            'fecha_ultimo_mantenimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = ['nombre', 'origen', 'destino', 'distancia_km', 'duracion_horas', 
                  'precio_base', 'estado', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la ruta'}),
            'origen': forms.Select(attrs={'class': 'form-control'}),
            'destino': forms.Select(attrs={'class': 'form-control'}),
            'distancia_km': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'duracion_horas': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'precio_base': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class ViajeForm(forms.ModelForm):
    class Meta:
        model = Viaje
        fields = ['bus', 'ruta', 'conductor', 'fecha_salida', 'fecha_llegada_estimada', 
                  'pasajeros_confirmados', 'estado', 'observaciones']
        widgets = {
            'bus': forms.Select(attrs={'class': 'form-control'}),
            'ruta': forms.Select(attrs={'class': 'form-control'}),
            'conductor': forms.Select(attrs={'class': 'form-control'}),
            'fecha_salida': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'fecha_llegada_estimada': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'pasajeros_confirmados': forms.NumberInput(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class ConductorForm(forms.ModelForm):
    class Meta:
        model = Conductor
        fields = ['numero_cedula', 'nombres', 'apellidos', 'numero_licencia', 
                  'fecha_vencimiento_licencia', 'telefono', 'email', 'estado', 'foto']
        widgets = {
            'numero_cedula': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Número de cédula'}),
            'nombres': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombres'}),
            'apellidos': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
            'numero_licencia': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Número de licencia'}),
            'fecha_vencimiento_licencia': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'foto': forms.FileInput(attrs={'class': 'form-control'}),
        }
