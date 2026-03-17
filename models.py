# models.py -
from typing import List
from datetime import datetime

class PlantaGeneracion:
    def __init__(self, codigo: str, nombre: str, tipo: str, ubicacion: str,
                 coordenadas: str, extension_ha: float, capacidad_mw: float,
                 fecha_marcha: str, inversion: float, vida_util: int, estado: str):
        self.codigo = codigo
        self.nombre = nombre
        self.tipo = tipo
        self.ubicacion = ubicacion
        self.coordenadas = coordenadas
        self.extension_ha = extension_ha
        self.capacidad_mw = capacidad_mw
        self.fecha_marcha = fecha_marcha
        self.inversion = inversion
        self.vida_util = vida_util
        self.estado = estado

class EquipoGeneracion:
    def __init__(self, n_serie: str, tipo_especifico: str, marca: str, modelo: str,
                 potencia: float, fecha_instalacion: str, eficiencia: float,
                 mantenimientos: str, ultima_revision: str, estado: str):
        self.n_serie = n_serie
        self.tipo_especifico = tipo_especifico
        self.marca = marca
        self.modelo = modelo
        self.potencia = potencia
        self.fecha_instalacion = fecha_instalacion
        self.eficiencia = eficiencia
        self.mantenimientos = mantenimientos
        self.ultima_revision = ultima_revision
        self.estado = estado

class EstacionMeteorologica:
    def __init__(self, codigo: str, ubicacion: str, coordenadas: str, equipos: str,
                 frecuencia: str, ultima_calibracion: str, estado: str):
        self.codigo = codigo
        self.ubicacion = ubicacion
        self.coordenadas = coordenadas
        self.equipos = equipos
        self.frecuencia = frecuencia
        self.ultima_calibracion = ultima_calibracion
        self.estado = estado

class LecturaMeteorologica:
    def __init__(self, estacion: str, fecha_hora: str, tipo_lectura: str,
                 valor: float, unidad: str, validacion: str):
        self.estacion = estacion
        self.fecha_hora = fecha_hora
        self.tipo_lectura = tipo_lectura
        self.valor = valor
        self.unidad = unidad
        self.validacion = validacion

# ✅ NOMBRES CORREGIDOS - coinciden con lo que busca gui.py
plantas_db: List[PlantaGeneracion] = []
equipos_db: List[EquipoGeneracion] = []
estaciones_db: List[EstacionMeteorologica] = []
lecturas_db: List[LecturaMeteorologica] = []
