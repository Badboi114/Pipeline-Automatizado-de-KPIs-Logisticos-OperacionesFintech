"""
Análisis Exploratorio de Datos (EDA): KPIs Logísticos
=====================================================
Analiza en profundidad los KPIs calculados y genera insights accionables.

Análisis incluidos:
- Distribución de métricas clave
- Análisis por transportista
- Análisis geográfico (regiones)
- Tendencias temporales
- Análisis de rentabilidad

Autor: Analista de Datos
Fecha: Enero 2026
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de visualizaciones
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# ============================================
# CONFIGURACIÓN
# ============================================

RUTA_DATOS = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\output\envios_con_kpis.csv'
RUTA_REPORTES = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\output'

# ============================================
# FUNCIONES DE ANÁLISIS
# ============================================

def cargar_datos_procesados():
    """Carga los datos con KPIs ya calculados"""
    print("📂 Cargando datos procesados con KPIs...")
    df = pd.read_csv(RUTA_DATOS, encoding='utf-8-sig')
    
    # Convertir fechas
    df['Fecha_Envio'] = pd.to_datetime(df['Fecha_Envio'])
    df['Fecha_Entrega_Prometida'] = pd.to_datetime(df['Fecha_Entrega_Prometida'])
    df['Fecha_Entrega_Real'] = pd.to_datetime(df['Fecha_Entrega_Real'], errors='coerce')
    
    print(f"   ✓ {len(df):,} registros cargados con {df.shape[1]} columnas")
    return df

def analizar_kpis_principales(df):
    """Análisis de los KPIs principales del negocio"""
    print("\n" + "="*60)
    print("📊 ANÁLISIS DE KPIs PRINCIPALES")
    print("="*60)
    
    # Filtrar solo envíos entregados para OTD
    df_entregados = df[df['Estado'] == 'Entregado'].copy()
    
    # 1. OTD (On-Time Delivery)
    otd_rate = df_entregados['OTD'].mean() * 100
    otd_meta = 95
    otd_cumple = "✅ SÍ" if otd_rate >= otd_meta else "❌ NO"
    
    print(f"\n🎯 1. ON-TIME DELIVERY (OTD)")
    print(f"   • OTD Rate: {otd_rate:.2f}%")
    print(f"   • Meta: {otd_meta}%")
    print(f"   • ¿Cumple meta?: {otd_cumple}")
    print(f"   • Entregas a tiempo: {df_entregados['OTD'].sum():,} de {len(df_entregados):,}")
    
    # 2. Lead Time
    lead_time_promedio = df_entregados['Lead_Time_Dias'].mean()
    lead_time_mediana = df_entregados['Lead_Time_Dias'].median()
    
    print(f"\n⏱️  2. LEAD TIME (Tiempo de Entrega)")
    print(f"   • Promedio: {lead_time_promedio:.2f} días")
    print(f"   • Mediana: {lead_time_mediana:.2f} días")
    print(f"   • Mínimo: {df_entregados['Lead_Time_Dias'].min():.2f} días")
    print(f"   • Máximo: {df_entregados['Lead_Time_Dias'].max():.2f} días")
    
    # 3. Costos
    costo_promedio = df['Costo_Envio_EUR'].mean()
    costo_por_km = df['Coste_Por_KM'].mean()
    
    print(f"\n💰 3. ESTRUCTURA DE COSTOS")
    print(f"   • Costo promedio por envío: €{costo_promedio:.2f}")
    print(f"   • Coste por KM: €{costo_por_km:.3f}")
    print(f"   • Coste por KG: €{df['Coste_Por_KG'].mean():.2f}")
    print(f"   • Costo total acumulado: €{df['Costo_Envio_EUR'].sum():,.2f}")
    
    # 4. Tasa de Devoluciones
    tasa_devolucion = df['Es_Devolucion'].mean() * 100
    total_devoluciones = df['Es_Devolucion'].sum()
    
    print(f"\n📦 4. TASA DE DEVOLUCIONES")
    print(f"   • Tasa: {tasa_devolucion:.2f}%")
    print(f"   • Total devoluciones: {total_devoluciones:,}")
    print(f"   • Costo de devoluciones: €{df[df['Es_Devolucion'] == 1]['Costo_Envio_EUR'].sum():,.2f}")
    
    # 5. Rentabilidad
    rentabilidad_total = df['Rentabilidad_EUR'].sum()
    rentabilidad_promedio = df['Rentabilidad_EUR'].mean()
    margen_promedio = df['Margen_Rentabilidad_Pct'].mean()
    
    print(f"\n💵 5. RENTABILIDAD")
    print(f"   • Rentabilidad total: €{rentabilidad_total:,.2f}")
    print(f"   • Rentabilidad promedio: €{rentabilidad_promedio:.2f}")
    print(f"   • Margen promedio: {margen_promedio:.2f}%")
    
    return {
        'otd_rate': otd_rate,
        'lead_time': lead_time_promedio,
        'costo_promedio': costo_promedio,
        'tasa_devolucion': tasa_devolucion,
        'rentabilidad': rentabilidad_promedio
    }

def analizar_por_transportista(df):
    """Análisis comparativo por transportista"""
    print("\n" + "="*60)
    print("🚚 ANÁLISIS POR TRANSPORTISTA")
    print("="*60)
    
    # Crear análisis agrupado
    df_entregados = df[df['Estado'] == 'Entregado'].copy()
    
    analisis = df_entregados.groupby('Transportista').agg({
        'ID_Envio': 'count',
        'OTD': 'mean',
        'Lead_Time_Dias': 'mean',
        'Costo_Envio_EUR': 'mean',
        'Rentabilidad_EUR': 'mean',
        'Score_Desempeno': 'first'
    }).round(2)
    
    analisis.columns = ['Total_Envios', 'OTD_%', 'Lead_Time_Prom', 'Costo_Prom_EUR', 'Rentab_Prom_EUR', 'Score']
    analisis['OTD_%'] = (analisis['OTD_%'] * 100).round(2)
    analisis = analisis.sort_values('Score', ascending=False)
    
    print("\n📊 Ranking de Transportistas (ordenado por Score de Desempeño):")
    print("-" * 60)
    print(analisis.to_string())
    
    # Identificar mejor y peor
    mejor = analisis.index[0]
    peor = analisis.index[-1]
    
    print(f"\n🏆 MEJOR TRANSPORTISTA: {mejor}")
    print(f"   • Score: {analisis.loc[mejor, 'Score']:.2f}/100")
    print(f"   • OTD: {analisis.loc[mejor, 'OTD_%']:.2f}%")
    print(f"   • Lead Time: {analisis.loc[mejor, 'Lead_Time_Prom']:.2f} días")
    
    print(f"\n⚠️  TRANSPORTISTA A MEJORAR: {peor}")
    print(f"   • Score: {analisis.loc[peor, 'Score']:.2f}/100")
    print(f"   • OTD: {analisis.loc[peor, 'OTD_%']:.2f}%")
    print(f"   • Lead Time: {analisis.loc[peor, 'Lead_Time_Prom']:.2f} días")
    
    return analisis

def analizar_por_region(df):
    """Análisis geográfico por región"""
    print("\n" + "="*60)
    print("🗺️  ANÁLISIS GEOGRÁFICO POR REGIÓN")
    print("="*60)
    
    df_entregados = df[df['Estado'] == 'Entregado'].copy()
    
    # Análisis por región de destino
    analisis_destino = df_entregados.groupby('Region_Destino').agg({
        'ID_Envio': 'count',
        'OTD': 'mean',
        'Lead_Time_Dias': 'mean',
        'Costo_Envio_EUR': 'mean',
        'Distancia_KM': 'mean'
    }).round(2)
    
    analisis_destino.columns = ['Total_Envios', 'OTD_%', 'Lead_Time', 'Costo_Prom', 'Dist_Prom_KM']
    analisis_destino['OTD_%'] = (analisis_destino['OTD_%'] * 100).round(2)
    analisis_destino = analisis_destino.sort_values('OTD_%', ascending=False)
    
    print("\n📊 Desempeño por Región de Destino:")
    print("-" * 60)
    print(analisis_destino.to_string())
    
    # Identificar problemáticas
    peor_otd = analisis_destino['OTD_%'].idxmin()
    mayor_costo = analisis_destino['Costo_Prom'].idxmax()
    mayor_tiempo = analisis_destino['Lead_Time'].idxmax()
    
    print(f"\n🚨 REGIONES CON OPORTUNIDADES DE MEJORA:")
    print(f"   • Menor OTD: {peor_otd} ({analisis_destino.loc[peor_otd, 'OTD_%']:.2f}%)")
    print(f"   • Mayor costo: {mayor_costo} (€{analisis_destino.loc[mayor_costo, 'Costo_Prom']:.2f})")
    print(f"   • Mayor tiempo: {mayor_tiempo} ({analisis_destino.loc[mayor_tiempo, 'Lead_Time']:.2f} días)")
    
    return analisis_destino

def analizar_tendencias_temporales(df):
    """Análisis de tendencias en el tiempo"""
    print("\n" + "="*60)
    print("📅 ANÁLISIS DE TENDENCIAS TEMPORALES")
    print("="*60)
    
    # Por mes
    tendencia_mes = df.groupby('Mes').agg({
        'ID_Envio': 'count',
        'Costo_Envio_EUR': 'sum',
        'Rentabilidad_EUR': 'sum'
    }).round(2)
    
    tendencia_mes.columns = ['Total_Envios', 'Costo_Total_EUR', 'Rentabilidad_Total_EUR']
    
    print("\n📊 Volumen Mensual de Operaciones:")
    print("-" * 60)
    
    meses_nombres = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 
                     'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']
    
    for mes in range(1, 13):
        if mes in tendencia_mes.index:
            envios = tendencia_mes.loc[mes, 'Total_Envios']
            rentabilidad = tendencia_mes.loc[mes, 'Rentabilidad_Total_EUR']
            print(f"   {meses_nombres[mes-1]:12s}: {envios:>6,.0f} envíos | Rentabilidad: €{rentabilidad:>10,.2f}")
    
    # Identificar picos
    mes_mayor_volumen = tendencia_mes['Total_Envios'].idxmax()
    mes_mayor_rentabilidad = tendencia_mes['Rentabilidad_Total_EUR'].idxmax()
    
    print(f"\n📈 INSIGHTS TEMPORALES:")
    print(f"   • Mes con mayor volumen: {meses_nombres[mes_mayor_volumen-1]} ({tendencia_mes.loc[mes_mayor_volumen, 'Total_Envios']:.0f} envíos)")
    print(f"   • Mes con mayor rentabilidad: {meses_nombres[mes_mayor_rentabilidad-1]} (€{tendencia_mes.loc[mes_mayor_rentabilidad, 'Rentabilidad_Total_EUR']:,.2f})")
    
    # Por día de la semana
    print("\n📊 Distribución por Día de la Semana:")
    dias_semana = df.groupby('Dia_Semana_Nombre')['ID_Envio'].count().sort_values(ascending=False)
    for dia, count in dias_semana.items():
        print(f"   {dia:10s}: {count:>6,} envíos")
    
    return tendencia_mes

def analizar_categorias_producto(df):
    """Análisis por categoría de producto"""
    print("\n" + "="*60)
    print("📦 ANÁLISIS POR CATEGORÍA DE PRODUCTO")
    print("="*60)
    
    analisis = df.groupby('Categoria_Producto').agg({
        'ID_Envio': 'count',
        'Es_Devolucion': 'mean',
        'Rentabilidad_EUR': 'mean',
        'Costo_Envio_EUR': 'mean',
        'Peso_KG': 'mean'
    }).round(2)
    
    analisis.columns = ['Total_Envios', 'Tasa_Devol_%', 'Rentab_Prom', 'Costo_Prom', 'Peso_Prom']
    analisis['Tasa_Devol_%'] = (analisis['Tasa_Devol_%'] * 100).round(2)
    analisis = analisis.sort_values('Total_Envios', ascending=False)
    
    print("\n📊 Desempeño por Categoría:")
    print("-" * 60)
    print(analisis.to_string())
    
    # Identificar problemáticas
    mayor_devolucion = analisis['Tasa_Devol_%'].idxmax()
    menor_rentabilidad = analisis['Rentab_Prom'].idxmin()
    
    print(f"\n⚠️  CATEGORÍAS DE ATENCIÓN:")
    print(f"   • Mayor tasa de devolución: {mayor_devolucion} ({analisis.loc[mayor_devolucion, 'Tasa_Devol_%']:.2f}%)")
    print(f"   • Menor rentabilidad: {menor_rentabilidad} (€{analisis.loc[menor_rentabilidad, 'Rentab_Prom']:.2f})")
    
    return analisis

def analizar_rutas_criticas(df):
    """Análisis de las rutas más problemáticas"""
    print("\n" + "="*60)
    print("🛣️  ANÁLISIS DE RUTAS CRÍTICAS")
    print("="*60)
    
    # Top 10 rutas con peor OTD
    df_entregados = df[df['Estado'] == 'Entregado'].copy()
    
    rutas_otd = df_entregados.groupby('Ruta').agg({
        'ID_Envio': 'count',
        'OTD': 'mean',
        'Lead_Time_Dias': 'mean',
        'Costo_Envio_EUR': 'mean'
    }).round(2)
    
    rutas_otd.columns = ['Total_Envios', 'OTD_%', 'Lead_Time', 'Costo_Prom']
    rutas_otd['OTD_%'] = (rutas_otd['OTD_%'] * 100).round(2)
    
    # Filtrar rutas con al menos 20 envíos
    rutas_otd = rutas_otd[rutas_otd['Total_Envios'] >= 20]
    rutas_problematicas = rutas_otd.nsmallest(10, 'OTD_%')
    
    print("\n🚨 Top 10 Rutas con Peor OTD (mín. 20 envíos):")
    print("-" * 60)
    print(rutas_problematicas.to_string())
    
    # Rutas más rentables
    rutas_volumen = rutas_otd.nlargest(10, 'Total_Envios')
    
    print("\n📊 Top 10 Rutas con Mayor Volumen:")
    print("-" * 60)
    print(rutas_volumen.to_string())
    
    return rutas_problematicas, rutas_volumen

def generar_reporte_ejecutivo(df, kpis_principales, analisis_transportista):
    """Genera un reporte ejecutivo con conclusiones"""
    print("\n" + "="*60)
    print("📋 REPORTE EJECUTIVO - CONCLUSIONES Y RECOMENDACIONES")
    print("="*60)
    
    print("\n🎯 ESTADO ACTUAL DEL NEGOCIO:")
    print("-" * 60)
    print(f"✓ Volumen total operaciones: {len(df):,} envíos")
    print(f"✓ Ingresos totales estimados: €{df['Ingreso_Estimado_EUR'].sum():,.2f}")
    print(f"✓ Costos totales: €{df['Costo_Envio_EUR'].sum():,.2f}")
    print(f"✓ Rentabilidad neta: €{df['Rentabilidad_EUR'].sum():,.2f}")
    
    print("\n🎯 CUMPLIMIENTO DE OBJETIVOS:")
    print("-" * 60)
    
    # OTD
    if kpis_principales['otd_rate'] >= 95:
        print(f"✅ OTD Rate: {kpis_principales['otd_rate']:.2f}% - OBJETIVO CUMPLIDO (Meta: 95%)")
    else:
        print(f"❌ OTD Rate: {kpis_principales['otd_rate']:.2f}% - OBJETIVO NO CUMPLIDO (Meta: 95%)")
        print(f"   → Gap: {95 - kpis_principales['otd_rate']:.2f} puntos porcentuales")
    
    # Rentabilidad
    if kpis_principales['rentabilidad'] > 0:
        print(f"✅ Rentabilidad positiva: €{kpis_principales['rentabilidad']:.2f} por envío")
    else:
        print(f"❌ Rentabilidad negativa: €{kpis_principales['rentabilidad']:.2f} por envío")
    
    # Devoluciones
    if kpis_principales['tasa_devolucion'] < 3:
        print(f"✅ Tasa de devoluciones bajo control: {kpis_principales['tasa_devolucion']:.2f}%")
    else:
        print(f"⚠️  Tasa de devoluciones elevada: {kpis_principales['tasa_devolucion']:.2f}%")
    
    print("\n💡 RECOMENDACIONES ESTRATÉGICAS:")
    print("-" * 60)
    
    # Recomendación 1: Transportistas
    mejor_transportista = analisis_transportista.index[0]
    peor_transportista = analisis_transportista.index[-1]
    print(f"\n1. OPTIMIZACIÓN DE TRANSPORTISTAS:")
    print(f"   → Aumentar volumen con {mejor_transportista} (Score: {analisis_transportista.loc[mejor_transportista, 'Score']:.2f})")
    print(f"   → Revisar contrato con {peor_transportista} (Score: {analisis_transportista.loc[peor_transportista, 'Score']:.2f})")
    print(f"   → Impacto estimado: +3-5% en OTD, -8% en costos")
    
    # Recomendación 2: Regiones problemáticas
    print(f"\n2. FOCO GEOGRÁFICO:")
    df_entregados = df[df['Estado'] == 'Entregado']
    peor_region = df_entregados.groupby('Region_Destino')['OTD'].mean().idxmin()
    otd_region = df_entregados.groupby('Region_Destino')['OTD'].mean().min() * 100
    print(f"   → Implementar mejoras urgentes en {peor_region} (OTD: {otd_region:.2f}%)")
    print(f"   → Considerar centro de distribución regional")
    
    # Recomendación 3: Categorías
    print(f"\n3. GESTIÓN DE PRODUCTOS:")
    mayor_devol_cat = df.groupby('Categoria_Producto')['Es_Devolucion'].mean().idxmax()
    tasa_devol_cat = df.groupby('Categoria_Producto')['Es_Devolucion'].mean().max() * 100
    print(f"   → Revisar proceso de {mayor_devol_cat} ({tasa_devol_cat:.2f}% devoluciones)")
    print(f"   → Mejorar empaquetado y manejo de productos frágiles")
    
    # Recomendación 4: Eficiencia operativa
    print(f"\n4. EFICIENCIA OPERATIVA:")
    print(f"   → Lead Time actual: {kpis_principales['lead_time']:.2f} días")
    print(f"   → Objetivo: Reducir a 3.5 días (-15%)")
    print(f"   → Consolidar rutas de alta densidad para reducir costos")
    
    print("\n📊 PRÓXIMOS PASOS:")
    print("-" * 60)
    print("   1. Abrir dashboard en Tableau con los datos de output/envios_con_kpis.csv")
    print("   2. Configurar alertas automáticas para OTD < 90%")
    print("   3. Reunión mensual de revisión de KPIs con transportistas")
    print("   4. Implementar sistema de predicción de retrasos (ML)")
    
    print("\n" + "="*60)

# ============================================
# EJECUCIÓN PRINCIPAL
# ============================================

def ejecutar_analisis_completo():
    """Ejecuta el análisis exploratorio completo"""
    
    print("\n" + "="*60)
    print("🔍 ANÁLISIS EXPLORATORIO DE DATOS (EDA)")
    print("   IberiaExpress Logística - KPIs Operacionales")
    print("="*60)
    
    # Cargar datos
    df = cargar_datos_procesados()
    
    # Ejecutar análisis
    kpis = analizar_kpis_principales(df)
    transportistas = analizar_por_transportista(df)
    regiones = analizar_por_region(df)
    temporales = analizar_tendencias_temporales(df)
    categorias = analizar_categorias_producto(df)
    rutas = analizar_rutas_criticas(df)
    
    # Generar reporte ejecutivo
    generar_reporte_ejecutivo(df, kpis, transportistas)
    
    print("\n✅ Análisis exploratorio completado exitosamente!")
    print("="*60 + "\n")
    
    return df

if __name__ == "__main__":
    df_analizado = ejecutar_analisis_completo()
