# utils.py -
from typing import List, Dict, Any
from models import (PlantaGeneracion, EquipoGeneracion, EstacionMeteorologica,
                   LecturaMeteorologica, plantas_db, equipos_db, estaciones_db, lecturas_db)

def validar_codigo(codigo: str, db: List, attr: str = 'codigo') -> bool:
    """Verifica si código ya existe en la lista"""
    return not any(getattr(item, attr, None) == codigo for item in db)

def agregar_planta(data: Dict[str, Any]) -> bool:
    """Agrega planta validando código único"""
    if not validar_codigo(data['codigo'], plantas_db):
        return False
    planta = PlantaGeneracion(**data)
    plantas_db.append(planta)
    return True

def agregar_equipo(data: Dict[str, Any]) -> bool:
    """Agrega equipo validando número de serie"""
    if not validar_codigo(data['n_serie'], equipos_db, 'n_serie'):
        return False
    equipo = EquipoGeneracion(**data)
    equipos_db.append(equipo)
    return True

def agregar_estacion(data: Dict[str, Any]) -> bool:
    """✅ FUNCIÓN QUE FALTABA - Agrega estación meteorológica"""
    if not validar_codigo(data['codigo'], estaciones_db):
        return False
    estacion = EstacionMeteorologica(**data)
    estaciones_db.append(estacion)
    return True

def agregar_lectura(data: Dict[str, Any]) -> bool:
    """Agrega lectura meteorológica (sin validación de código único)"""
    lectura = LecturaMeteorologica(**data)
    lecturas_db.append(lectura)
    return True

def obtener_tabla_plantas() -> List[Dict]:
    """✅ Para mostrar en tablas - formato legible"""
    return [{
        'codigo': p.codigo,
        'nombre': p.nombre,
        'tipo': p.tipo,
        'capacidad': p.capacidad_mw,
        'estado': p.estado
    } for p in plantas_db]

def obtener_tabla_equipos() -> List[Dict]:
    """✅ Para mostrar equipos en tabla"""
    return [{
        'serie': e.n_serie,
        'tipo': e.tipo_especifico,
        'marca': e.marca,
        'potencia': e.potencia,
        'estado': e.estado
    } for e in equipos_db]

def obtener_tabla_estaciones() -> List[Dict]:
    """✅ Para mostrar estaciones en tabla"""
    return [{
        'codigo': e.codigo,
        'ubicacion': e.ubicacion,
        'equipos': e.equipos,
        'estado': e.estado
    } for e in estaciones_db]
