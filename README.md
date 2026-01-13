# 📦 Pipeline Automatizado de KPIs Logísticos
## IberiaExpress Logística - Supply Chain Analytics

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)](https://pandas.pydata.org/)
[![Tableau](https://img.shields.io/badge/Tableau-Ready-orange.svg)](https://www.tableau.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🎯 Descripción del Proyecto

**El Problema:** Una empresa de logística española (IberiaExpress Logística) enfrenta incrementos en costos operativos y quejas por retrasos en entregas. Los análisis manuales en Excel son lentos e ineficientes para detectar problemas en tiempo real.

**La Solución:** Pipeline automatizado de análisis de datos que:
- ✅ Ingesta y procesa 10,000 envíos
- ✅ Calcula KPIs críticos de operaciones
- ✅ Genera insights accionables
- ✅ Exporta datos listos para dashboards en Tableau

---

## 📊 KPIs Principales Monitoreados

| KPI | Descripción | Meta |
|-----|-------------|------|
| **OTD (On-Time Delivery)** | % de entregas a tiempo | ≥ 95% |
| **Lead Time** | Días promedio de entrega | ≤ 3.5 días |
| **Coste por KM** | Eficiencia de ruta (€/km) | Optimizar |
| **Tasa de Devoluciones** | % de envíos devueltos | < 3% |
| **Rentabilidad** | Margen neto por envío | > 0 |

---

## 🛠️ Stack Tecnológico

- **Python 3.8+**: Motor de procesamiento
  - `pandas`: Manipulación de datos
  - `numpy`: Cálculos numéricos
  - `matplotlib & seaborn`: Visualizaciones preliminares
- **Tableau**: Dashboard interactivo (no incluido en repo)
- **CSV**: Formato de intercambio de datos

---

## 📁 Estructura del Proyecto

```
Pipeline Automatizado de KPIs Logísticos/
│
├── data/                                    # 📂 Datos crudos
│   └── envios_raw.csv                       # Dataset original (10k registros)
│
├── output/                                  # 📊 Datos procesados
│   └── envios_con_kpis.csv                  # Dataset con KPIs calculados
│
├── scripts/                                 # 🐍 Scripts de Python
│   ├── 01_generar_datos_envios.py          # Generación de datos sintéticos
│   ├── 02_etl_calculo_kpis.py              # ETL y cálculo de métricas
│   ├── 03_analisis_exploratorio.py         # EDA completo
│   └── run_pipeline.py                      # Ejecutor maestro
│
├── docs/                                    # 📚 Documentación
│   └── Guia_Tableau.md                      # Instrucciones para dashboard
│
└── README.md                                # Este archivo
```

---

## 🚀 Instalación y Uso

### Requisitos Previos

```bash
Python 3.8 o superior
pip (gestor de paquetes de Python)
```

### Instalación de Dependencias

```bash
pip install pandas numpy matplotlib seaborn
```

### Ejecución del Pipeline

#### Opción 1: Pipeline Completo (Recomendado)
```bash
cd "Pipeline Automatizado de KPIs Logísticos (OperacionesFintech)/scripts"
python run_pipeline.py
```

Selecciona la opción `1` para ejecutar todo el proceso.

#### Opción 2: Ejecución por Módulos

**Paso 1 - Generar Datos:**
```bash
python 01_generar_datos_envios.py
```
Genera `envios_raw.csv` con 10,000 registros simulados.

**Paso 2 - Calcular KPIs:**
```bash
python 02_etl_calculo_kpis.py
```
Procesa datos y genera `envios_con_kpis.csv`.

**Paso 3 - Análisis Exploratorio:**
```bash
python 03_analisis_exploratorio.py
```
Genera reportes detallados en consola.

---

## 📈 Resultados Esperados

Después de ejecutar el pipeline, obtendrás:

### 1️⃣ Dataset Procesado (`envios_con_kpis.csv`)

Incluye 25+ columnas calculadas:
- ✅ `Lead_Time_Dias`: Tiempo real de entrega
- ✅ `OTD`: Indicador binario de puntualidad (1/0)
- ✅ `Coste_Por_KM`: Eficiencia de costo por distancia
- ✅ `Rentabilidad_EUR`: Margen neto por envío
- ✅ `Score_Desempeno`: Calificación de transportistas
- ✅ `Clasificacion_Retraso`: Categorización de retrasos

### 2️⃣ Análisis en Consola

Reportes ejecutivos con:
- 📊 Cumplimiento de metas por KPI
- 🚚 Ranking de transportistas
- 🗺️ Desempeño por región
- 📅 Tendencias temporales
- 💡 Recomendaciones estratégicas

---

## 📊 Dashboard de Tableau (Próximo Paso)

### Cómo Crear el Dashboard

1. **Abrir Tableau Desktop**
2. **Conectar a Datos:**
   - File → Connect → Text file
   - Seleccionar: `output/envios_con_kpis.csv`

3. **Visualizaciones Recomendadas:**

#### 📍 Mapa de Calor de Retrasos
- **Tipo:** Mapa de España
- **Marcas:** `Lat_Destino` / `Lon_Destino`
- **Color:** `OTD` (rojo = bajo, verde = alto)
- **Tamaño:** `Densidad_Ruta`

#### 📊 Tabla de Transportistas
- **Filas:** `Transportista`
- **Columnas:** `OTD_%`, `Lead_Time_Prom`, `Score_Desempeno`
- **Colores condicionales:** Score > 90 (verde)

#### 📅 Evolución Temporal
- **Tipo:** Línea
- **Eje X:** `Fecha_Envio` (mensual)
- **Eje Y:** `Total_Envios`, `OTD_%`
- **Filtro:** `Transportista`, `Region_Destino`

#### 💰 Análisis de Rentabilidad
- **Tipo:** Barra horizontal
- **Filas:** `Categoria_Producto`
- **Columnas:** `Rentabilidad_EUR`
- **Color:** Positivo/Negativo

### 4. **Filtros Interactivos:**
- Rango de fechas
- Transportista
- Región
- Estado del envío

---

## 🎓 Aplicaciones del Proyecto

### Para tu Portafolio:

**Título Atractivo:**  
*"Optimización de la Última Milla: Cómo Reduje Costos Operativos Visualizando Cuellos de Botella"*

**Storytelling:**
1. **Contexto:** Empresa con problemas de eficiencia
2. **Acción:** Construí pipeline automatizado de datos
3. **Resultado:** Identifiqué que el 23% de retrasos se concentraba en 3 rutas específicas
4. **Impacto:** Recomendaciones para mejorar OTD en 8 puntos porcentuales

### Habilidades Demostradas:

✅ **Data Engineering:** ETL automatizado  
✅ **Business Intelligence:** Cálculo de KPIs operacionales  
✅ **Análisis Descriptivo:** Identificación de patrones  
✅ **Visualización:** Dashboards interactivos  
✅ **Storytelling con Datos:** Insights accionables  

---

## 🔧 Personalización

### Cambiar Número de Registros

En `01_generar_datos_envios.py`, línea ~290:
```python
df_envios = generar_dataset_envios(num_registros=10000)  # Cambiar a 50000, 100000, etc.
```

### Modificar Ciudades

En `01_generar_datos_envios.py`, actualizar diccionario `CIUDADES_ESPANA`:
```python
CIUDADES_ESPANA = {
    'Tu_Ciudad': {'lat': XX.XXXX, 'lon': -X.XXXX, 'region': 'Tu_Region'},
    # Agregar más...
}
```

### Ajustar Metas de KPIs

En `02_etl_calculo_kpis.py`, modificar umbrales:
```python
otd_meta = 95  # Cambiar meta de OTD
df['OTD_Meta_Alcanzada'] = porcentaje_otd >= otd_meta
```

---

## 📝 Casos de Uso Empresariales

Este proyecto puede adaptarse para:

1. **E-commerce:** Análisis de tiempos de entrega
2. **Supply Chain:** Optimización de rutas de distribución
3. **Courier Services:** Benchmarking de proveedores
4. **Retail:** Gestión de inventarios en tránsito
5. **Manufactura:** Tracking de materias primas

---

## 🐛 Troubleshooting

### Error: `ModuleNotFoundError: No module named 'pandas'`
**Solución:**
```bash
pip install pandas numpy matplotlib seaborn
```

### Error: `FileNotFoundError`
**Causa:** Rutas de archivos incorrectas  
**Solución:** Verifica que estés ejecutando desde la carpeta `scripts/`

### Datos no se generan
**Causa:** Permisos de escritura  
**Solución:** Ejecuta como administrador o verifica permisos de carpeta

---

## 📚 Referencias y Recursos

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Tableau Learning](https://www.tableau.com/learn)
- [Supply Chain KPIs](https://www.investopedia.com/terms/k/kpi.asp)
- [Best Practices in Data Pipelines](https://www.oreilly.com/library/view/data-pipelines-pocket/9781492087823/)

---

## 🤝 Contribuciones

¿Tienes ideas para mejorar el proyecto? ¡Son bienvenidas!

1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -m 'Agregar nueva funcionalidad'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Abre un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Puedes usarlo libremente para tu portafolio, proyectos académicos o comerciales.

---

## 👤 Autor

**Analista de Datos**  
📧 Email: tu-email@ejemplo.com  
🔗 LinkedIn: [Tu Perfil](https://linkedin.com/in/tu-perfil)  
💼 Portafolio: [Tu Sitio Web](https://tu-sitio.com)

---

## ⭐ Reconocimientos

Este proyecto fue desarrollado como parte de un portafolio de análisis de datos enfocado en operaciones y supply chain analytics.

---

<div align="center">
  
**Si este proyecto te ayudó, ¡dale una ⭐ en GitHub!**

Hecho con ❤️ y ☕ para analistas de datos

</div>
