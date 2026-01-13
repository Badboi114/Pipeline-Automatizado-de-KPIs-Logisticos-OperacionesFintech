"""
Script de Generación de Datos: IberiaExpress Logística
======================================================
Genera un dataset simulado de 10,000 envíos con datos realistas
para análisis de operaciones logísticas en España.

Autor: Analista de Datos
Fecha: Enero 2026
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Configuración de semilla para reproducibilidad
np.random.seed(42)
random.seed(42)

# ============================================
# CONFIGURACIÓN DE DATOS MAESTROS
# ============================================

# Ciudades principales de España con coordenadas aproximadas
CIUDADES_ESPANA = {
    'Madrid': {'lat': 40.4168, 'lon': -3.7038, 'region': 'Centro'},
    'Barcelona': {'lat': 41.3851, 'lon': 2.1734, 'region': 'Cataluña'},
    'Valencia': {'lat': 39.4699, 'lon': -0.3763, 'region': 'Levante'},
    'Sevilla': {'lat': 37.3891, 'lon': -5.9845, 'region': 'Andalucía'},
    'Zaragoza': {'lat': 41.6488, 'lon': -0.8891, 'region': 'Aragón'},
    'Málaga': {'lat': 36.7213, 'lon': -4.4214, 'region': 'Andalucía'},
    'Murcia': {'lat': 37.9922, 'lon': -1.1307, 'region': 'Murcia'},
    'Bilbao': {'lat': 43.2630, 'lon': -2.9350, 'region': 'País Vasco'},
    'Alicante': {'lat': 38.3452, 'lon': -0.4810, 'region': 'Levante'},
    'Córdoba': {'lat': 37.8882, 'lon': -4.7794, 'region': 'Andalucía'},
    'Valladolid': {'lat': 41.6523, 'lon': -4.7245, 'region': 'Castilla y León'},
    'Vigo': {'lat': 42.2406, 'lon': -8.7207, 'region': 'Galicia'},
    'Gijón': {'lat': 43.5322, 'lon': -5.6611, 'region': 'Asturias'},
    'Granada': {'lat': 37.1773, 'lon': -3.5986, 'region': 'Andalucía'},
    'A Coruña': {'lat': 43.3623, 'lon': -8.4115, 'region': 'Galicia'},
    'Pamplona': {'lat': 42.8125, 'lon': -1.6458, 'region': 'Navarra'},
    'Santander': {'lat': 43.4623, 'lon': -3.8099, 'region': 'Cantabria'},
    'Toledo': {'lat': 39.8628, 'lon': -4.0273, 'region': 'Centro'},
    'Salamanca': {'lat': 40.9701, 'lon': -5.6635, 'region': 'Castilla y León'},
    'Cádiz': {'lat': 36.5271, 'lon': -6.2886, 'region': 'Andalucía'}
}

# Transportistas con características de desempeño
TRANSPORTISTAS = {
    'Seur Express': {'confiabilidad': 0.92, 'costo_base': 1.0, 'velocidad': 0.9},
    'MRW Premium': {'confiabilidad': 0.95, 'costo_base': 1.15, 'velocidad': 0.95},
    'Correos España': {'confiabilidad': 0.85, 'costo_base': 0.85, 'velocidad': 0.75},
    'DHL Express': {'confiabilidad': 0.98, 'costo_base': 1.35, 'velocidad': 0.98},
    'GLS Standard': {'confiabilidad': 0.88, 'costo_base': 0.95, 'velocidad': 0.82},
    'Nacex Urgent': {'confiabilidad': 0.90, 'costo_base': 1.05, 'velocidad': 0.88}
}

# Categorías de productos con características
CATEGORIAS_PRODUCTOS = {
    'Electrónica': {'peso_promedio': 2.5, 'fragilidad': 0.8, 'valor_promedio': 350},
    'Ropa y Textil': {'peso_promedio': 0.8, 'fragilidad': 0.1, 'valor_promedio': 45},
    'Alimentación': {'peso_promedio': 3.5, 'fragilidad': 0.3, 'valor_promedio': 28},
    'Muebles': {'peso_promedio': 15.0, 'fragilidad': 0.6, 'valor_promedio': 280},
    'Libros': {'peso_promedio': 1.2, 'fragilidad': 0.2, 'valor_promedio': 22},
    'Juguetes': {'peso_promedio': 1.8, 'fragilidad': 0.4, 'valor_promedio': 35},
    'Cosmética': {'peso_promedio': 0.5, 'fragilidad': 0.5, 'valor_promedio': 42},
    'Deportes': {'peso_promedio': 4.0, 'fragilidad': 0.3, 'valor_promedio': 85}
}

# Estados de envío posibles
ESTADOS_ENVIO = ['Entregado', 'En tránsito', 'Retrasado', 'Devuelto', 'Perdido']

# ============================================
# FUNCIONES DE GENERACIÓN
# ============================================

def calcular_distancia(ciudad_origen, ciudad_destino):
    """Calcula distancia euclidiana aproximada entre dos ciudades (km)"""
    lat1, lon1 = CIUDADES_ESPANA[ciudad_origen]['lat'], CIUDADES_ESPANA[ciudad_origen]['lon']
    lat2, lon2 = CIUDADES_ESPANA[ciudad_destino]['lat'], CIUDADES_ESPANA[ciudad_destino]['lon']
    
    # Aproximación simple (111 km por grado de latitud/longitud)
    distancia = np.sqrt((lat2 - lat1)**2 + (lon2 - lon1)**2) * 111
    return round(distancia, 2)

def generar_fecha_envio(fecha_inicio, dias_rango):
    """Genera fecha aleatoria de envío"""
    dias_aleatorios = random.randint(0, dias_rango)
    return fecha_inicio + timedelta(days=dias_aleatorios)

def generar_tiempo_entrega(distancia, transportista, categoria):
    """Calcula tiempo de entrega basado en múltiples factores"""
    # Tiempo base por distancia
    tiempo_base = distancia / 500  # días por cada 500 km
    
    # Factor de velocidad del transportista
    velocidad = TRANSPORTISTAS[transportista]['velocidad']
    
    # Factor de complejidad del producto
    fragilidad = CATEGORIAS_PRODUCTOS[categoria]['fragilidad']
    
    # Cálculo con variabilidad
    tiempo_estimado = tiempo_base / velocidad * (1 + fragilidad * 0.3)
    tiempo_real = tiempo_estimado * random.uniform(0.85, 1.4)
    
    return max(1, round(tiempo_real, 2))

def calcular_costo_envio(distancia, peso, transportista):
    """Calcula costo de envío basado en distancia, peso y transportista"""
    costo_base_km = 0.15  # euros por km
    costo_base_peso = 2.50  # euros por kg
    
    costo_transportista = TRANSPORTISTAS[transportista]['costo_base']
    
    costo = (distancia * costo_base_km + peso * costo_base_peso) * costo_transportista
    
    # Añadir variabilidad ±10%
    costo *= random.uniform(0.9, 1.1)
    
    return round(costo, 2)

def determinar_estado_envio(transportista, dias_reales, dias_prometidos):
    """Determina el estado final del envío"""
    confiabilidad = TRANSPORTISTAS[transportista]['confiabilidad']
    
    # Probabilidad de problemas
    if random.random() > confiabilidad:
        # Hay un problema
        problema = random.choices(
            ['Retrasado', 'Devuelto', 'Perdido'],
            weights=[0.75, 0.20, 0.05]
        )[0]
        return problema
    
    # Entrega exitosa
    if dias_reales <= dias_prometidos * 1.1:  # 10% de tolerancia
        return 'Entregado'
    else:
        return 'Retrasado'

# ============================================
# GENERACIÓN DEL DATASET PRINCIPAL
# ============================================

def generar_dataset_envios(num_registros=10000):
    """Genera el dataset completo de envíos logísticos"""
    
    print(f"🚀 Generando {num_registros:,} registros de envíos...")
    print("=" * 60)
    
    # Inicializar listas para almacenar datos
    datos = []
    
    # Fecha de inicio del análisis (últimos 12 meses)
    fecha_inicio = datetime(2025, 1, 1)
    dias_rango = 365
    
    # Ciudades más frecuentes como origen (centros de distribución)
    ciudades_origen_principales = ['Madrid', 'Barcelona', 'Valencia', 'Sevilla']
    
    for i in range(num_registros):
        # Progreso
        if (i + 1) % 2000 == 0:
            print(f"   ✓ Procesados {i + 1:,} registros...")
        
        # 1. Generar ID único
        id_envio = f"IEL-{2025}-{str(i + 1).zfill(6)}"
        
        # 2. Seleccionar ciudades (70% desde centros principales)
        if random.random() < 0.7:
            ciudad_origen = random.choice(ciudades_origen_principales)
        else:
            ciudad_origen = random.choice(list(CIUDADES_ESPANA.keys()))
        
        ciudad_destino = random.choice(list(CIUDADES_ESPANA.keys()))
        
        # Evitar mismo origen y destino
        while ciudad_destino == ciudad_origen:
            ciudad_destino = random.choice(list(CIUDADES_ESPANA.keys()))
        
        # 3. Calcular distancia
        distancia = calcular_distancia(ciudad_origen, ciudad_destino)
        
        # 4. Seleccionar categoría de producto
        categoria = random.choices(
            list(CATEGORIAS_PRODUCTOS.keys()),
            weights=[0.25, 0.20, 0.15, 0.10, 0.08, 0.08, 0.07, 0.07]
        )[0]
        
        # 5. Generar peso del paquete
        peso_base = CATEGORIAS_PRODUCTOS[categoria]['peso_promedio']
        peso = round(max(0.1, random.gauss(peso_base, peso_base * 0.3)), 2)
        
        # 6. Seleccionar transportista
        transportista = random.choice(list(TRANSPORTISTAS.keys()))
        
        # 7. Generar fechas
        fecha_envio = generar_fecha_envio(fecha_inicio, dias_rango)
        
        # Días prometidos (SLA del transportista)
        dias_prometidos = max(1, int(distancia / 400) + random.randint(1, 3))
        
        # Días reales de entrega
        dias_reales = generar_tiempo_entrega(distancia, transportista, categoria)
        
        fecha_entrega_prometida = fecha_envio + timedelta(days=dias_prometidos)
        fecha_entrega_real = fecha_envio + timedelta(days=dias_reales)
        
        # 8. Calcular costo
        costo = calcular_costo_envio(distancia, peso, transportista)
        
        # 9. Determinar estado
        estado = determinar_estado_envio(transportista, dias_reales, dias_prometidos)
        
        # 10. Información adicional
        region_origen = CIUDADES_ESPANA[ciudad_origen]['region']
        region_destino = CIUDADES_ESPANA[ciudad_destino]['region']
        valor_producto = round(CATEGORIAS_PRODUCTOS[categoria]['valor_promedio'] * random.uniform(0.7, 1.5), 2)
        
        # Construir registro
        registro = {
            'ID_Envio': id_envio,
            'Fecha_Envio': fecha_envio.strftime('%Y-%m-%d'),
            'Fecha_Entrega_Prometida': fecha_entrega_prometida.strftime('%Y-%m-%d'),
            'Fecha_Entrega_Real': fecha_entrega_real.strftime('%Y-%m-%d') if estado == 'Entregado' else None,
            'Ciudad_Origen': ciudad_origen,
            'Region_Origen': region_origen,
            'Ciudad_Destino': ciudad_destino,
            'Region_Destino': region_destino,
            'Distancia_KM': distancia,
            'Transportista': transportista,
            'Categoria_Producto': categoria,
            'Peso_KG': peso,
            'Valor_Producto_EUR': valor_producto,
            'Costo_Envio_EUR': costo,
            'Dias_Prometidos': dias_prometidos,
            'Dias_Reales': dias_reales if estado == 'Entregado' else None,
            'Estado': estado,
            'Lat_Origen': CIUDADES_ESPANA[ciudad_origen]['lat'],
            'Lon_Origen': CIUDADES_ESPANA[ciudad_origen]['lon'],
            'Lat_Destino': CIUDADES_ESPANA[ciudad_destino]['lat'],
            'Lon_Destino': CIUDADES_ESPANA[ciudad_destino]['lon']
        }
        
        datos.append(registro)
    
    # Crear DataFrame
    df = pd.DataFrame(datos)
    
    print(f"\n✅ Dataset generado exitosamente!")
    print(f"   • Total de registros: {len(df):,}")
    print(f"   • Periodo: {df['Fecha_Envio'].min()} a {df['Fecha_Envio'].max()}")
    print(f"   • Ciudades únicas (origen): {df['Ciudad_Origen'].nunique()}")
    print(f"   • Ciudades únicas (destino): {df['Ciudad_Destino'].nunique()}")
    print(f"   • Transportistas: {df['Transportista'].nunique()}")
    
    return df

# ============================================
# EJECUCIÓN PRINCIPAL
# ============================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("📦 GENERADOR DE DATOS - IberiaExpress Logística")
    print("   Pipeline Automatizado de KPIs Logísticos")
    print("="*60 + "\n")
    
    # Generar dataset
    df_envios = generar_dataset_envios(num_registros=10000)
    
    # Guardar archivo CSV crudo
    ruta_salida = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\data\envios_raw.csv'
    df_envios.to_csv(ruta_salida, index=False, encoding='utf-8-sig')
    
    print(f"\n💾 Archivo guardado en:")
    print(f"   {ruta_salida}")
    
    # Mostrar preview
    print("\n📊 Preview de los datos (primeras 5 filas):")
    print("="*60)
    print(df_envios.head())
    
    print("\n📈 Estadísticas Descriptivas:")
    print("="*60)
    print(df_envios[['Distancia_KM', 'Peso_KG', 'Costo_Envio_EUR', 'Dias_Prometidos']].describe())
    
    print("\n🎯 Distribución de Estados de Envío:")
    print("="*60)
    print(df_envios['Estado'].value_counts())
    
    print("\n" + "="*60)
    print("✅ Proceso completado exitosamente!")
    print("="*60 + "\n")
