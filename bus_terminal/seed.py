# Datos de prueba - Terminal de Buses

from buses.models import Terminal, Ruta, Bus, Conductor, Viaje
from django.utils import timezone
from datetime import timedelta

# Crear Terminales
terminal_bogota = Terminal.objects.create(
    nombre="Terminal Bogotá Centro",
    ciudad="Bogotá",
    direccion="Cra 10 #20-30, Centro",
    telefono="+57 1 3334567",
    email="bogota@terminal.com",
    capacidad=500,
    activo=True
)

terminal_medellin = Terminal.objects.create(
    nombre="Terminal Medellín",
    ciudad="Medellín",
    direccion="Cra 47 #28-95, La Candelaria",
    telefono="+57 4 2654321",
    email="medellin@terminal.com",
    capacidad=450,
    activo=True
)

terminal_cali = Terminal.objects.create(
    nombre="Terminal Cali",
    ciudad="Cali",
    direccion="Cra 1 #10-20, San Antonio",
    telefono="+57 2 4432211",
    email="cali@terminal.com",
    capacidad=300,
    activo=True
)

terminal_barranquilla = Terminal.objects.create(
    nombre="Terminal Barranquilla",
    ciudad="Barranquilla",
    direccion="Cra 33 #28-15, Centro",
    telefono="+57 5 3789456",
    email="barranquilla@terminal.com",
    capacidad=350,
    activo=True
)

# Crear Rutas
ruta_bog_med = Ruta.objects.create(
    nombre="Bogotá - Medellín",
    origen=terminal_bogota,
    destino=terminal_medellin,
    distancia_km=430,
    duracion_horas=8.5,
    precio_base=85000,
    estado="activa",
    descripcion="Ruta principal entre Bogotá y Medellín"
)

ruta_bog_cali = Ruta.objects.create(
    nombre="Bogotá - Cali",
    origen=terminal_bogota,
    destino=terminal_cali,
    distancia_km=480,
    duracion_horas=10,
    precio_base=95000,
    estado="activa",
    descripcion="Ruta hacia el occidente del país"
)

ruta_med_bar = Ruta.objects.create(
    nombre="Medellín - Barranquilla",
    origen=terminal_medellin,
    destino=terminal_barranquilla,
    distancia_km=650,
    duracion_horas=12,
    precio_base=115000,
    estado="activa",
    descripcion="Ruta al norte de Colombia"
)

ruta_cali_bar = Ruta.objects.create(
    nombre="Cali - Barranquilla",
    origen=terminal_cali,
    destino=terminal_barranquilla,
    distancia_km=720,
    duracion_horas=14,
    precio_base=125000,
    estado="activa",
    descripcion="Ruta costera"
)

# Crear Conductores
conductor1 = Conductor.objects.create(
    numero_cedula="1023456789",
    nombres="Juan",
    apellidos="Pérez García",
    numero_licencia="LIC-001-2024",
    fecha_vencimiento_licencia=timezone.now().date() + timedelta(days=365),
    telefono="+57 320 1234567",
    email="juan.perez@email.com",
    estado="activo"
)

conductor2 = Conductor.objects.create(
    numero_cedula="1098765432",
    nombres="Carlos",
    apellidos="Rodríguez López",
    numero_licencia="LIC-002-2024",
    fecha_vencimiento_licencia=timezone.now().date() + timedelta(days=200),
    telefono="+57 300 9876543",
    email="carlos.rodriguez@email.com",
    estado="activo"
)

conductor3 = Conductor.objects.create(
    numero_cedula="1156789012",
    nombres="María",
    apellidos="González Martínez",
    numero_licencia="LIC-003-2024",
    fecha_vencimiento_licencia=timezone.now().date() + timedelta(days=180),
    telefono="+57 310 5555555",
    email="maria.gonzalez@email.com",
    estado="activo"
)

# Crear Buses
bus1 = Bus.objects.create(
    placa="BOG001",
    tipo="bus",
    capacidad_pasajeros=50,
    marca="Mercedes Benz",
    modelo="O-500",
    anio_fabricacion=2020,
    estado="disponible",
    conductor_asignado=conductor1,
    ruta=ruta_bog_med,
    km_actual=45000,
    fecha_ultimo_mantenimiento=timezone.now().date() - timedelta(days=30)
)

bus2 = Bus.objects.create(
    placa="BOG002",
    tipo="bus",
    capacidad_pasajeros=45,
    marca="Volvo",
    modelo="B7R",
    anio_fabricacion=2021,
    estado="disponible",
    conductor_asignado=conductor2,
    ruta=ruta_bog_cali,
    km_actual=38000,
    fecha_ultimo_mantenimiento=timezone.now().date() - timedelta(days=15)
)

bus3 = Bus.objects.create(
    placa="MED001",
    tipo="buseta",
    capacidad_pasajeros=35,
    marca="Hino",
    modelo="RK",
    anio_fabricacion=2019,
    estado="mantenimiento",
    conductor_asignado=conductor3,
    ruta=ruta_med_bar,
    km_actual=62000,
    fecha_ultimo_mantenimiento=timezone.now().date() - timedelta(days=5)
)

bus4 = Bus.objects.create(
    placa="CAL001",
    tipo="microbus",
    capacidad_pasajeros=30,
    marca="Chevrolet",
    modelo="Bluebird",
    anio_fabricacion=2018,
    estado="disponible",
    conductor_asignado=None,
    ruta=ruta_cali_bar,
    km_actual=55000,
    fecha_ultimo_mantenimiento=timezone.now().date() - timedelta(days=45)
)

print("✅ Datos de prueba cargados exitosamente!")
print(f"   - 4 Terminales")
print(f"   - 4 Rutas")
print(f"   - 3 Conductores")
print(f"   - 4 Buses")
