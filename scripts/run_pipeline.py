"""
Script Maestro: Ejecutor del Pipeline Completo
==============================================
Ejecuta todo el pipeline de datos de principio a fin:
1. Generación de datos sintéticos
2. ETL y cálculo de KPIs
3. Análisis exploratorio

Autor: Analista de Datos
Fecha: Enero 2026
"""

import sys
import os
from datetime import datetime

# ============================================
# BANNER DEL PROYECTO
# ============================================

def mostrar_banner():
    """Muestra el banner del proyecto"""
    print("\n" + "="*70)
    print("║" + " "*68 + "║")
    print("║" + "  📦 PIPELINE AUTOMATIZADO DE KPIs LOGÍSTICOS  ".center(68) + "║")
    print("║" + "  IberiaExpress Logística - Supply Chain Analytics  ".center(68) + "║")
    print("║" + " "*68 + "║")
    print("="*70)
    print(f"  🕐 Iniciado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70 + "\n")

def mostrar_menu():
    """Muestra el menú de opciones"""
    print("\n" + "="*70)
    print("OPCIONES DE EJECUCIÓN:")
    print("="*70)
    print("  1️⃣  Ejecutar Pipeline Completo (Recomendado)")
    print("  2️⃣  Solo Generar Datos (10,000 envíos)")
    print("  3️⃣  Solo ETL y Cálculo de KPIs")
    print("  4️⃣  Solo Análisis Exploratorio")
    print("  0️⃣  Salir")
    print("="*70)

def ejecutar_paso(numero, nombre, script_path):
    """Ejecuta un paso del pipeline"""
    print("\n" + "─"*70)
    print(f"PASO {numero}: {nombre}")
    print("─"*70 + "\n")
    
    try:
        # Ejecutar el script
        with open(script_path, 'r', encoding='utf-8') as f:
            code = f.read()
        exec(code, {'__name__': '__main__'})
        
        print(f"\n✅ Paso {numero} completado exitosamente!\n")
        return True
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {script_path}")
        return False
    except Exception as e:
        print(f"❌ Error en Paso {numero}: {str(e)}")
        return False

def ejecutar_pipeline_completo():
    """Ejecuta todo el pipeline de principio a fin"""
    
    # Definir rutas de scripts
    base_path = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\scripts'
    
    scripts = [
        {
            'numero': 1,
            'nombre': 'Generación de Datos Sintéticos',
            'path': os.path.join(base_path, '01_generar_datos_envios.py')
        },
        {
            'numero': 2,
            'nombre': 'ETL y Cálculo de KPIs',
            'path': os.path.join(base_path, '02_etl_calculo_kpis.py')
        },
        {
            'numero': 3,
            'nombre': 'Análisis Exploratorio de Datos',
            'path': os.path.join(base_path, '03_analisis_exploratorio.py')
        }
    ]
    
    inicio = datetime.now()
    exitos = 0
    
    for script in scripts:
        if ejecutar_paso(script['numero'], script['nombre'], script['path']):
            exitos += 1
        else:
            print("\n⚠️  Pipeline interrumpido debido a error.")
            break
    
    fin = datetime.now()
    duracion = (fin - inicio).total_seconds()
    
    # Resumen final
    print("\n" + "="*70)
    print("📊 RESUMEN DE EJECUCIÓN")
    print("="*70)
    print(f"  ✓ Pasos completados: {exitos}/{len(scripts)}")
    print(f"  ⏱️  Duración total: {duracion:.2f} segundos")
    print(f"  🕐 Finalizado: {fin.strftime('%Y-%m-%d %H:%M:%S')}")
    
    if exitos == len(scripts):
        print("\n  ✅ ¡PIPELINE COMPLETADO EXITOSAMENTE!")
        print("\n  📂 Archivos generados:")
        print("     • data/envios_raw.csv")
        print("     • output/envios_con_kpis.csv")
        print("\n  🔜 SIGUIENTE PASO:")
        print("     Abre Tableau y carga 'output/envios_con_kpis.csv'")
        print("     para crear el dashboard interactivo.")
    else:
        print("\n  ⚠️  Pipeline completado parcialmente.")
    
    print("="*70 + "\n")

def main():
    """Función principal con menú interactivo"""
    
    mostrar_banner()
    
    base_path = r'c:\Users\4dm1n\OneDrive - Universidad Privada Domingo Savio\Escritorio\AnalistaDeDatos\Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)\scripts'
    
    while True:
        mostrar_menu()
        opcion = input("\n  Selecciona una opción (0-4): ").strip()
        
        if opcion == '0':
            print("\n  👋 ¡Hasta luego! Pipeline cerrado.\n")
            break
            
        elif opcion == '1':
            print("\n  🚀 Ejecutando pipeline completo...")
            ejecutar_pipeline_completo()
            
        elif opcion == '2':
            path = os.path.join(base_path, '01_generar_datos_envios.py')
            ejecutar_paso(1, 'Generación de Datos', path)
            
        elif opcion == '3':
            path = os.path.join(base_path, '02_etl_calculo_kpis.py')
            ejecutar_paso(2, 'ETL y KPIs', path)
            
        elif opcion == '4':
            path = os.path.join(base_path, '03_analisis_exploratorio.py')
            ejecutar_paso(3, 'Análisis Exploratorio', path)
            
        else:
            print("\n  ❌ Opción no válida. Por favor selecciona 0-4.")
        
        # Preguntar si desea continuar
        continuar = input("\n  ¿Deseas realizar otra operación? (s/n): ").strip().lower()
        if continuar != 's':
            print("\n  👋 ¡Hasta luego!\n")
            break

if __name__ == "__main__":
    main()
