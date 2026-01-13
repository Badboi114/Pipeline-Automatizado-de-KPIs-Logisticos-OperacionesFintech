"""
ETL y Cálculo de KPIs: IberiaExpress Logística
==============================================
Procesa los datos crudos de envíos y calcula métricas críticas de operaciones.

KPIs Calculados:
- Lead Time (Días exactos de entrega)
- OTD (On-Time Delivery): Entregas a tiempo
- Coste por KM: Eficiencia de ruta
- Tasa de Devoluciones
- Rentabilidad por Envío

Autor: Analista de Datos
Fecha: Enero 2026
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================
# CONFIGURACIÓN DE RUTAS
# ============================================

RUTA_DATOS_RAW = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\data\envios_raw.csv'
RUTA_DATOS_PROCESADOS = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\output\envios_con_kpis.csv'

# ============================================
# FUNCIONES DE TRANSFORMACIÓN
# ============================================

def cargar_datos():
    """Carga el dataset crudo de envíos"""
    print("📂 Cargando datos crudos...")
    df = pd.read_csv(RUTA_DATOS_RAW, encoding='utf-8-sig')
    
    # Convertir fechas a datetime
    df['Fecha_Envio'] = pd.to_datetime(df['Fecha_Envio'])
    df['Fecha_Entrega_Prometida'] = pd.to_datetime(df['Fecha_Entrega_Prometida'])
    df['Fecha_Entrega_Real'] = pd.to_datetime(df['Fecha_Entrega_Real'], errors='coerce')
    
    print(f"   ✓ {len(df):,} registros cargados")
    return df

def calcular_lead_time(df):
    """Calcula el Lead Time (días entre envío y entrega real)"""
    print("\n📊 Calculando Lead Time...")
    
    # Para envíos entregados
    df['Lead_Time_Dias'] = (df['Fecha_Entrega_Real'] - df['Fecha_Envio']).dt.days
    
    # Para envíos no entregados, usar días desde envío hasta hoy
    hoy = datetime.now()
    mascara_no_entregado = df['Estado'] != 'Entregado'
    df.loc[mascara_no_entregado, 'Lead_Time_Dias'] = (hoy - df.loc[mascara_no_entregado, 'Fecha_Envio']).dt.days
    
    print(f"   ✓ Lead Time promedio: {df['Lead_Time_Dias'].mean():.2f} días")
    return df

def calcular_otd(df):
    """Calcula On-Time Delivery (OTD): 1 si llegó a tiempo, 0 si no"""
    print("\n📊 Calculando OTD (On-Time Delivery)...")
    
    # OTD solo aplica para envíos entregados
    df['OTD'] = 0
    
    mascara_entregado = df['Estado'] == 'Entregado'
    
    # Comparar fecha real vs prometida (con 1 día de tolerancia)
    df.loc[mascara_entregado, 'OTD'] = np.where(
        df.loc[mascara_entregado, 'Fecha_Entrega_Real'] <= 
        df.loc[mascara_entregado, 'Fecha_Entrega_Prometida'] + pd.Timedelta(days=1),
        1, 0
    )
    
    # Calcular porcentaje OTD
    total_entregados = mascara_entregado.sum()
    entregas_a_tiempo = df.loc[mascara_entregado, 'OTD'].sum()
    porcentaje_otd = (entregas_a_tiempo / total_entregados * 100) if total_entregados > 0 else 0
    
    print(f"   ✓ OTD Rate: {porcentaje_otd:.2f}% ({entregas_a_tiempo:,}/{total_entregados:,})")
    
    # Marcar meta alcanzada (>95%)
    df['OTD_Meta_Alcanzada'] = porcentaje_otd >= 95
    
    return df

def calcular_coste_por_km(df):
    """Calcula eficiencia de costo: EUR por kilómetro"""
    print("\n📊 Calculando Coste por KM...")
    
    df['Coste_Por_KM'] = df['Costo_Envio_EUR'] / df['Distancia_KM']
    df['Coste_Por_KM'] = df['Coste_Por_KM'].round(3)
    
    print(f"   ✓ Coste promedio por KM: €{df['Coste_Por_KM'].mean():.3f}")
    return df

def calcular_coste_por_kg(df):
    """Calcula eficiencia de peso: EUR por kilogramo"""
    print("\n📊 Calculando Coste por KG...")
    
    df['Coste_Por_KG'] = df['Costo_Envio_EUR'] / df['Peso_KG']
    df['Coste_Por_KG'] = df['Coste_Por_KG'].round(2)
    
    print(f"   ✓ Coste promedio por KG: €{df['Coste_Por_KG'].mean():.2f}")
    return df

def calcular_rentabilidad(df):
    """Calcula la rentabilidad estimada por envío"""
    print("\n📊 Calculando Rentabilidad...")
    
    # Asumimos que cobramos 15% del valor del producto como tarifa base
    df['Ingreso_Estimado_EUR'] = df['Valor_Producto_EUR'] * 0.15
    
    # Rentabilidad = Ingreso - Costo
    df['Rentabilidad_EUR'] = df['Ingreso_Estimado_EUR'] - df['Costo_Envio_EUR']
    df['Rentabilidad_EUR'] = df['Rentabilidad_EUR'].round(2)
    
    # Margen de rentabilidad (%)
    df['Margen_Rentabilidad_Pct'] = (df['Rentabilidad_EUR'] / df['Ingreso_Estimado_EUR'] * 100).round(2)
    
    rentabilidad_promedio = df['Rentabilidad_EUR'].mean()
    print(f"   ✓ Rentabilidad promedio por envío: €{rentabilidad_promedio:.2f}")
    
    return df

def clasificar_retraso(df):
    """Clasifica el nivel de retraso en categorías"""
    print("\n📊 Clasificando Retrasos...")
    
    df['Dias_Retraso'] = 0
    mascara_entregado = df['Estado'] == 'Entregado'
    
    df.loc[mascara_entregado, 'Dias_Retraso'] = (
        df.loc[mascara_entregado, 'Fecha_Entrega_Real'] - 
        df.loc[mascara_entregado, 'Fecha_Entrega_Prometida']
    ).dt.days
    
    # Clasificación
    def clasificar(dias):
        if dias <= 0:
            return 'A Tiempo'
        elif dias <= 2:
            return 'Retraso Leve (1-2 días)'
        elif dias <= 5:
            return 'Retraso Moderado (3-5 días)'
        else:
            return 'Retraso Severo (>5 días)'
    
    df['Clasificacion_Retraso'] = df['Dias_Retraso'].apply(clasificar)
    
    print("   ✓ Distribución de Retrasos:")
    print(df['Clasificacion_Retraso'].value_counts().to_string().replace('\n', '\n     '))
    
    return df

def calcular_tasa_devoluciones(df):
    """Calcula si el envío fue devuelto (para análisis por categoría)"""
    print("\n📊 Calculando Tasa de Devoluciones...")
    
    df['Es_Devolucion'] = (df['Estado'] == 'Devuelto').astype(int)
    
    tasa_devolucion = df['Es_Devolucion'].mean() * 100
    print(f"   ✓ Tasa de Devolución Global: {tasa_devolucion:.2f}%")
    
    return df

def calcular_metricas_temporales(df):
    """Extrae componentes temporales para análisis"""
    print("\n📊 Extrayendo Métricas Temporales...")
    
    df['Año'] = df['Fecha_Envio'].dt.year
    df['Mes'] = df['Fecha_Envio'].dt.month
    df['Mes_Nombre'] = df['Fecha_Envio'].dt.strftime('%B')
    df['Trimestre'] = df['Fecha_Envio'].dt.quarter
    df['Dia_Semana'] = df['Fecha_Envio'].dt.dayofweek
    df['Dia_Semana_Nombre'] = df['Fecha_Envio'].dt.strftime('%A')
    df['Semana_Año'] = df['Fecha_Envio'].dt.isocalendar().week
    
    print(f"   ✓ Rango temporal: {df['Año'].min()}-{df['Año'].max()}")
    
    return df

def calcular_densidad_ruta(df):
    """Calcula densidad de envíos por ruta (origen-destino)"""
    print("\n📊 Calculando Densidad de Rutas...")
    
    df['Ruta'] = df['Ciudad_Origen'] + ' → ' + df['Ciudad_Destino']
    
    # Contar frecuencia de cada ruta
    densidad = df['Ruta'].value_counts()
    df['Densidad_Ruta'] = df['Ruta'].map(densidad)
    
    print(f"   ✓ Rutas únicas: {df['Ruta'].nunique():,}")
    print(f"   ✓ Ruta más frecuente: {densidad.index[0]} ({densidad.iloc[0]:,} envíos)")
    
    return df

def calcular_score_desempeno_transportista(df):
    """Calcula un score de desempeño para cada transportista"""
    print("\n📊 Calculando Score de Desempeño por Transportista...")
    
    # Factores: OTD (40%), Costo (30%), Lead Time (30%)
    stats_transportista = df[df['Estado'] == 'Entregado'].groupby('Transportista').agg({
        'OTD': 'mean',  # % de entregas a tiempo
        'Coste_Por_KM': 'mean',  # Costo promedio
        'Lead_Time_Dias': 'mean'  # Tiempo promedio
    }).reset_index()
    
    # Normalizar cada métrica (0-100)
    stats_transportista['OTD_Score'] = stats_transportista['OTD'] * 100
    stats_transportista['Costo_Score'] = (1 - (stats_transportista['Coste_Por_KM'] / stats_transportista['Coste_Por_KM'].max())) * 100
    stats_transportista['Tiempo_Score'] = (1 - (stats_transportista['Lead_Time_Dias'] / stats_transportista['Lead_Time_Dias'].max())) * 100
    
    # Score ponderado
    stats_transportista['Score_Desempeno'] = (
        stats_transportista['OTD_Score'] * 0.4 +
        stats_transportista['Costo_Score'] * 0.3 +
        stats_transportista['Tiempo_Score'] * 0.3
    ).round(2)
    
    # Merge al dataframe principal
    df = df.merge(
        stats_transportista[['Transportista', 'Score_Desempeno']], 
        on='Transportista', 
        how='left'
    )
    
    print("   ✓ Top 3 Transportistas por Score:")
    top3 = stats_transportista.nlargest(3, 'Score_Desempeno')[['Transportista', 'Score_Desempeno']]
    print(top3.to_string(index=False).replace('\n', '\n     '))
    
    return df

def validar_calidad_datos(df):
    """Valida la calidad y consistencia de los datos procesados"""
    print("\n🔍 Validación de Calidad de Datos:")
    print("="*60)
    
    # 1. Valores nulos
    nulos = df.isnull().sum()
    nulos_pct = (nulos / len(df) * 100).round(2)
    nulos_df = pd.DataFrame({'Nulos': nulos, '%': nulos_pct})
    nulos_df = nulos_df[nulos_df['Nulos'] > 0]
    
    if len(nulos_df) > 0:
        print("   ⚠️  Columnas con valores nulos:")
        print(nulos_df.to_string().replace('\n', '\n     '))
    else:
        print("   ✓ No hay valores nulos")
    
    # 2. Valores negativos en métricas críticas
    metricas_criticas = ['Distancia_KM', 'Peso_KG', 'Costo_Envio_EUR', 'Lead_Time_Dias']
    negativos = {col: (df[col] < 0).sum() for col in metricas_criticas if col in df.columns}
    
    if any(negativos.values()):
        print("\n   ⚠️  Valores negativos detectados:")
        for col, count in negativos.items():
            if count > 0:
                print(f"     - {col}: {count} registros")
    else:
        print("   ✓ No hay valores negativos en métricas críticas")
    
    # 3. Distribución de estados
    print("\n   📊 Distribución de Estados:")
    estados = df['Estado'].value_counts()
    for estado, count in estados.items():
        pct = count / len(df) * 100
        print(f"     - {estado}: {count:,} ({pct:.2f}%)")
    
    print("="*60)

# ============================================
# PIPELINE PRINCIPAL DE ETL
# ============================================

def ejecutar_pipeline_etl():
    """Ejecuta el pipeline completo de ETL y cálculo de KPIs"""
    
    print("\n" + "="*60)
    print("🔄 PIPELINE ETL - Cálculo de KPIs Logísticos")
    print("="*60)
    
    # 1. Cargar datos
    df = cargar_datos()
    
    # 2. Calcular KPIs principales
    df = calcular_lead_time(df)
    df = calcular_otd(df)
    df = calcular_coste_por_km(df)
    df = calcular_coste_por_kg(df)
    df = calcular_rentabilidad(df)
    
    # 3. Métricas adicionales
    df = clasificar_retraso(df)
    df = calcular_tasa_devoluciones(df)
    df = calcular_metricas_temporales(df)
    df = calcular_densidad_ruta(df)
    df = calcular_score_desempeno_transportista(df)
    
    # 4. Validar calidad
    validar_calidad_datos(df)
    
    # 5. Guardar datos procesados
    print(f"\n💾 Guardando datos procesados...")
    df.to_csv(RUTA_DATOS_PROCESADOS, index=False, encoding='utf-8-sig')
    print(f"   ✓ Archivo guardado: envios_con_kpis.csv")
    
    # 6. Resumen ejecutivo
    print("\n" + "="*60)
    print("📈 RESUMEN EJECUTIVO DE KPIs")
    print("="*60)
    
    print(f"\n🎯 MÉTRICAS CLAVE:")
    print(f"   • Total de Envíos: {len(df):,}")
    print(f"   • Envíos Entregados: {(df['Estado'] == 'Entregado').sum():,}")
    print(f"   • OTD Rate: {df[df['Estado'] == 'Entregado']['OTD'].mean() * 100:.2f}%")
    print(f"   • Lead Time Promedio: {df['Lead_Time_Dias'].mean():.2f} días")
    print(f"   • Costo Promedio por Envío: €{df['Costo_Envio_EUR'].mean():.2f}")
    print(f"   • Coste por KM: €{df['Coste_Por_KM'].mean():.3f}")
    print(f"   • Tasa de Devoluciones: {df['Es_Devolucion'].mean() * 100:.2f}%")
    print(f"   • Rentabilidad Promedio: €{df['Rentabilidad_EUR'].mean():.2f}")
    
    print(f"\n🏆 MEJOR TRANSPORTISTA:")
    mejor = df.groupby('Transportista')['Score_Desempeno'].first().idxmax()
    score_mejor = df.groupby('Transportista')['Score_Desempeno'].first().max()
    print(f"   • {mejor} (Score: {score_mejor:.2f}/100)")
    
    print(f"\n🚨 ÁREAS DE MEJORA:")
    retrasos_severos = (df['Clasificacion_Retraso'] == 'Retraso Severo (>5 días)').sum()
    print(f"   • Retrasos Severos: {retrasos_severos:,} envíos")
    
    peor_region = df.groupby('Region_Destino')['OTD'].mean().idxmin()
    otd_peor = df.groupby('Region_Destino')['OTD'].mean().min() * 100
    print(f"   • Región con Menor OTD: {peor_region} ({otd_peor:.2f}%)")
    
    print("\n" + "="*60)
    print("✅ Pipeline ETL completado exitosamente!")
    print("="*60 + "\n")
    
    return df

# ============================================
# EJECUCIÓN
# ============================================

if __name__ == "__main__":
    df_final = ejecutar_pipeline_etl()
    
    print("💡 Siguiente paso: Abrir envios_con_kpis.csv en Tableau para visualización")
