from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime

class Terminal(models.Model):
    """Modelo para las terminales de buses"""
    nombre = models.CharField(max_length=100, unique=True)
    ciudad = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    capacidad = models.IntegerField(validators=[MinValueValidator(1)])
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Terminales"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.ciudad}"


class Ruta(models.Model):
    """Modelo para las rutas de buses"""
    ESTADO_CHOICES = [
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
        ('mantenimiento', 'Mantenimiento'),
    ]
    
    nombre = models.CharField(max_length=100, unique=True)
    origen = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='rutas_origen')
    destino = models.ForeignKey(Terminal, on_delete=models.PROTECT, related_name='rutas_destino')
    distancia_km = models.FloatField(validators=[MinValueValidator(1)])
    duracion_horas = models.FloatField(validators=[MinValueValidator(0.5)])
    precio_base = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activa')
    descripcion = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Rutas"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.origen.nombre} → {self.destino.nombre})"


class Bus(models.Model):
    """Modelo para los buses"""
    ESTADO_CHOICES = [
        ('disponible', 'Disponible'),
        ('ocupado', 'Ocupado'),
        ('mantenimiento', 'Mantenimiento'),
        ('fuera_servicio', 'Fuera de Servicio'),
    ]
    
    TIPO_CHOICES = [
        ('microbus', 'Microbic'),
        ('bus', 'Bus'),
        ('buseta', 'Buseta'),
        ('minivan', 'Minivín'),
    ]
    
    placa = models.CharField(max_length=10, unique=True)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    capacidad_pasajeros = models.IntegerField(validators=[MinValueValidator(1)])
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio_fabricacion = models.IntegerField(
        validators=[MinValueValidator(1990), MaxValueValidator(datetime.now().year)]
    )
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='disponible')
    conductor_asignado = models.ForeignKey(
        'Conductor', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='buses'
    )
    ruta = models.ForeignKey(Ruta, on_delete=models.SET_NULL, null=True, blank=True, related_name='buses')
    km_actual = models.FloatField(default=0, validators=[MinValueValidator(0)])
    fecha_ultimo_mantenimiento = models.DateField(null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Buses"
        ordering = ['placa']
    
    def __str__(self):
        return f"{self.placa} - {self.get_tipo_display()}"
    
    def pasajeros_disponibles(self):
        return self.capacidad_pasajeros - self.viajes.filter(estado='activo').count()


class Conductor(models.Model):
    """Modelo para los conductores"""
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('licencia_vencida', 'Licencia Vencida'),
        ('en_descanso', 'En Descanso'),
    ]
    
    numero_cedula = models.CharField(max_length=20, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    numero_licencia = models.CharField(max_length=20, unique=True)
    fecha_vencimiento_licencia = models.DateField()
    telefono = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo')
    fecha_ingreso = models.DateField(auto_now_add=True)
    foto = models.ImageField(upload_to='conductores/', blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Conductores"
        ordering = ['apellidos', 'nombres']
    
    def __str__(self):
        return f"{self.apellidos}, {self.nombres} - {self.numero_cedula}"
    
    def nombre_completo(self):
        return f"{self.nombres} {self.apellidos}"


class Viaje(models.Model):
    """Modelo para los viajes realizados"""
    ESTADO_CHOICES = [
        ('programado', 'Programado'),
        ('activo', 'En Curso'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
    ]
    
    bus = models.ForeignKey(Bus, on_delete=models.PROTECT, related_name='viajes')
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name='viajes')
    conductor = models.ForeignKey(Conductor, on_delete=models.PROTECT, related_name='viajes')
    fecha_salida = models.DateTimeField()
    fecha_llegada_estimada = models.DateTimeField()
    fecha_llegada_real = models.DateTimeField(null=True, blank=True)
    pasajeros_confirmados = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='programado')
    precio_final = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    observaciones = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Viajes"
        ordering = ['-fecha_salida']
    
    def __str__(self):
        return f"Viaje {self.id} - {self.bus.placa} - {self.fecha_salida.strftime('%d/%m/%Y %H:%M')}"
    
    def duracion_real(self):
        if self.fecha_llegada_real:
            return self.fecha_llegada_real - self.fecha_salida
        return None


class Pasajero(models.Model):
    """Modelo para los pasajeros"""
    TIPO_DOCUMENTO_CHOICES = [
        ('cc', 'Cédula de Ciudadanía'),
        ('ce', 'Cédula de Extranjería'),
        ('pasaporte', 'Pasaporte'),
    ]
    
    tipo_documento = models.CharField(max_length=20, choices=TIPO_DOCUMENTO_CHOICES)
    numero_documento = models.CharField(max_length=20, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    viaje = models.ForeignKey(Viaje, on_delete=models.CASCADE, related_name='pasajeros')
    asiento = models.IntegerField(validators=[MinValueValidator(1)])
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Pasajeros"
        unique_together = ['viaje', 'asiento']
        ordering = ['asiento']
    
    def __str__(self):
        return f"{self.apellidos}, {self.nombres} - Asiento {self.asiento}"
    
    def nombre_completo(self):
        return f"{self.nombres} {self.apellidos}"


class Mantenimiento(models.Model):
    """Modelo para el registro de mantenimiento de buses"""
    TIPO_MANTENIMIENTO_CHOICES = [
        ('preventivo', 'Preventivo'),
        ('correctivo', 'Correctivo'),
        ('inspección', 'Inspección'),
    ]
    
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='mantenimientos')
    tipo = models.CharField(max_length=20, choices=TIPO_MANTENIMIENTO_CHOICES)
    descripcion = models.TextField()
    fecha_inicio = models.DateTimeField()
    fecha_fin = models.DateTimeField(null=True, blank=True)
    costo = models.DecimalField(max_digits=10, decimal_places=2)
    observaciones = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Mantenimientos"
        ordering = ['-fecha_inicio']
    
    def __str__(self):
        return f"{self.bus.placa} - {self.get_tipo_display()} ({self.fecha_inicio.strftime('%d/%m/%Y')})"
