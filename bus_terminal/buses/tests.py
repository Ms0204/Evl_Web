from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from buses.models import Terminal, Bus, Ruta, Conductor, Viaje


class TerminalModelTest(TestCase):
    """Pruebas para el modelo Terminal"""
    
    def setUp(self):
        self.terminal = Terminal.objects.create(
            nombre="Terminal Bogotá",
            ciudad="Bogotá",
            direccion="Cra 10 #20",
            telefono="123456789",
            email="bogota@terminal.com",
            capacidad=500,
            activo=True
        )
    
    def test_terminal_creation(self):
        """Prueba que se crea una terminal correctamente"""
        self.assertEqual(self.terminal.nombre, "Terminal Bogotá")
        self.assertEqual(self.terminal.ciudad, "Bogotá")
        self.assertTrue(self.terminal.activo)
    
    def test_terminal_str(self):
        """Prueba la representación en string"""
        expected = "Terminal Bogotá - Bogotá"
        self.assertEqual(str(self.terminal), expected)


class BusModelTest(TestCase):
    """Pruebas para el modelo Bus"""
    
    def setUp(self):
        self.terminal_origen = Terminal.objects.create(
            nombre="Terminal Bogotá",
            ciudad="Bogotá",
            direccion="Cra 10 #20",
            capacidad=500,
            activo=True
        )
        
        self.terminal_destino = Terminal.objects.create(
            nombre="Terminal Medellín",
            ciudad="Medellín",
            direccion="Cra 47 #28",
            capacidad=450,
            activo=True
        )
        
        self.ruta = Ruta.objects.create(
            nombre="Bogotá - Medellín",
            origen=self.terminal_origen,
            destino=self.terminal_destino,
            distancia_km=430,
            duracion_horas=8.5,
            precio_base=85000,
            estado="activa"
        )
        
        self.bus = Bus.objects.create(
            placa="BOG001",
            tipo="bus",
            capacidad_pasajeros=50,
            marca="Mercedes Benz",
            modelo="O-500",
            anio_fabricacion=2020,
            estado="disponible",
            ruta=self.ruta,
            km_actual=45000
        )
    
    def test_bus_creation(self):
        """Prueba que se crea un bus correctamente"""
        self.assertEqual(self.bus.placa, "BOG001")
        self.assertEqual(self.bus.capacidad_pasajeros, 50)
        self.assertEqual(self.bus.estado, "disponible")
    
    def test_bus_str(self):
        """Prueba la representación en string"""
        expected = "BOG001 - Bus"
        self.assertEqual(str(self.bus), expected)
    
    def test_bus_placa_unique(self):
        """Prueba que la placa sea única"""
        with self.assertRaises(Exception):
            Bus.objects.create(
                placa="BOG001",
                tipo="bus",
                capacidad_pasajeros=50,
                marca="Mercedes Benz",
                modelo="O-500",
                anio_fabricacion=2020
            )


class RutaModelTest(TestCase):
    """Pruebas para el modelo Ruta"""
    
    def setUp(self):
        self.terminal_origen = Terminal.objects.create(
            nombre="Terminal Bogotá",
            ciudad="Bogotá",
            direccion="Cra 10 #20",
            capacidad=500,
            activo=True
        )
        
        self.terminal_destino = Terminal.objects.create(
            nombre="Terminal Medellín",
            ciudad="Medellín",
            direccion="Cra 47 #28",
            capacidad=450,
            activo=True
        )
        
        self.ruta = Ruta.objects.create(
            nombre="Bogotá - Medellín",
            origen=self.terminal_origen,
            destino=self.terminal_destino,
            distancia_km=430,
            duracion_horas=8.5,
            precio_base=85000,
            estado="activa"
        )
    
    def test_ruta_creation(self):
        """Prueba que se crea una ruta correctamente"""
        self.assertEqual(self.ruta.nombre, "Bogotá - Medellín")
        self.assertEqual(self.ruta.distancia_km, 430)
        self.assertEqual(self.ruta.precio_base, 85000)
    
    def test_ruta_str(self):
        """Prueba la representación en string"""
        expected = "Bogotá - Medellín (Terminal Bogotá → Terminal Medellín)"
        self.assertEqual(str(self.ruta), expected)


class ConductorModelTest(TestCase):
    """Pruebas para el modelo Conductor"""
    
    def setUp(self):
        self.conductor = Conductor.objects.create(
            numero_cedula="1023456789",
            nombres="Juan",
            apellidos="Pérez García",
            numero_licencia="LIC-001",
            fecha_vencimiento_licencia=timezone.now().date() + timedelta(days=365),
            telefono="320-1234567",
            email="juan@email.com",
            estado="activo"
        )
    
    def test_conductor_creation(self):
        """Prueba que se crea un conductor correctamente"""
        self.assertEqual(self.conductor.nombres, "Juan")
        self.assertEqual(self.conductor.apellidos, "Pérez García")
        self.assertEqual(self.conductor.estado, "activo")
    
    def test_conductor_nombre_completo(self):
        """Prueba el método nombre_completo"""
        expected = "Juan Pérez García"
        self.assertEqual(self.conductor.nombre_completo(), expected)
    
    def test_conductor_str(self):
        """Prueba la representación en string"""
        expected = "Pérez García, Juan - 1023456789"
        self.assertEqual(str(self.conductor), expected)


class ViajeModelTest(TestCase):
    """Pruebas para el modelo Viaje"""
    
    def setUp(self):
        # Crear terminales
        self.terminal_origen = Terminal.objects.create(
            nombre="Terminal Bogotá",
            ciudad="Bogotá",
            direccion="Cra 10 #20",
            capacidad=500,
            activo=True
        )
        
        self.terminal_destino = Terminal.objects.create(
            nombre="Terminal Medellín",
            ciudad="Medellín",
            direccion="Cra 47 #28",
            capacidad=450,
            activo=True
        )
        
        # Crear ruta
        self.ruta = Ruta.objects.create(
            nombre="Bogotá - Medellín",
            origen=self.terminal_origen,
            destino=self.terminal_destino,
            distancia_km=430,
            duracion_horas=8.5,
            precio_base=85000,
            estado="activa"
        )
        
        # Crear bus
        self.bus = Bus.objects.create(
            placa="BOG001",
            tipo="bus",
            capacidad_pasajeros=50,
            marca="Mercedes Benz",
            modelo="O-500",
            anio_fabricacion=2020,
            ruta=self.ruta
        )
        
        # Crear conductor
        self.conductor = Conductor.objects.create(
            numero_cedula="1023456789",
            nombres="Juan",
            apellidos="Pérez",
            numero_licencia="LIC-001",
            fecha_vencimiento_licencia=timezone.now().date() + timedelta(days=365),
            telefono="320-1234567"
        )
        
        # Crear viaje
        self.viaje = Viaje.objects.create(
            bus=self.bus,
            ruta=self.ruta,
            conductor=self.conductor,
            fecha_salida=timezone.now() + timedelta(hours=2),
            fecha_llegada_estimada=timezone.now() + timedelta(hours=10),
            pasajeros_confirmados=30,
            estado="programado"
        )
    
    def test_viaje_creation(self):
        """Prueba que se crea un viaje correctamente"""
        self.assertEqual(self.viaje.pasajeros_confirmados, 30)
        self.assertEqual(self.viaje.estado, "programado")
    
    def test_viaje_str(self):
        """Prueba la representación en string"""
        # Solo verificamos que contenga información clave
        viaje_str = str(self.viaje)
        self.assertIn("Viaje", viaje_str)
        self.assertIn("BOG001", viaje_str)


# Comando para ejecutar tests:
# python manage.py test buses
