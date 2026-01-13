# 📊 Guía Completa: Dashboard de Tableau para KPIs Logísticos

## 🎯 Objetivo del Dashboard

Crear un dashboard interactivo que permita a los gerentes de operaciones:
- Monitorear KPIs en tiempo real
- Identificar rutas problemáticas
- Comparar desempeño de transportistas
- Detectar patrones geográficos y temporales

---

## 📋 Preparación de Datos

### Paso 1: Verificar el Archivo CSV

Asegúrate de tener el archivo generado:
```
output/envios_con_kpis.csv
```

**Columnas clave que usaremos:**
- `Fecha_Envio`, `Ciudad_Origen`, `Ciudad_Destino`
- `Transportista`, `Categoria_Producto`
- `OTD`, `Lead_Time_Dias`, `Costo_Envio_EUR`
- `Lat_Destino`, `Lon_Destino`
- `Score_Desempeno`, `Rentabilidad_EUR`
- `Region_Destino`, `Estado`

---

## 🚀 Conexión de Datos en Tableau

### Paso 1: Abrir Tableau Desktop

1. **Archivo → Conectar → A un archivo**
2. Seleccionar: **Archivo de texto**
3. Navegar a: `output/envios_con_kpis.csv`
4. Click en **Abrir**

### Paso 2: Verificar Tipos de Datos

En la vista de fuente de datos, verifica:

| Campo | Tipo Correcto |
|-------|---------------|
| `Fecha_Envio` | Fecha |
| `OTD` | Número (entero) |
| `Lead_Time_Dias` | Número (decimal) |
| `Costo_Envio_EUR` | Número (decimal) |
| `Lat_Destino` | Número (decimal) |
| `Lon_Destino` | Número (decimal) |
| `Transportista` | Texto |

Si algún campo no está correcto:
- Click en el ícono del tipo de dato
- Seleccionar el tipo correcto

### Paso 3: Crear Campos Calculados

#### Campo Calculado 1: OTD Porcentaje
```
Nombre: OTD %
Fórmula: SUM([OTD]) / COUNT([ID_Envio]) * 100
```

#### Campo Calculado 2: Costo Total
```
Nombre: Costo Total
Fórmula: SUM([Costo_Envio_EUR])
```

#### Campo Calculado 3: Meta OTD (Referencia)
```
Nombre: Meta OTD
Fórmula: 95
```

#### Campo Calculado 4: Cumple Meta
```
Nombre: Cumple Meta OTD
Fórmula: IF SUM([OTD]) / COUNT([ID_Envio]) >= 0.95 THEN "Sí" ELSE "No" END
```

---

## 📊 Construcción de Visualizaciones

### Visualización 1: 📈 KPIs Principales (Tarjetas)

**Objetivo:** Mostrar métricas clave de un vistazo

#### Crear Hoja Nueva: "KPIs Resumen"

**Tarjeta 1: Total de Envíos**
1. Arrastra `ID_Envio` a **Texto**
2. Cambia agregación a **CNTD** (recuento distinto)
3. Formato: Click derecho → Formato → Números → Número (personalizado) → Separador de miles
4. **Color de fondo:** Azul claro

**Tarjeta 2: OTD Rate**
1. Arrastra el campo calculado `OTD %` a **Texto**
2. Formato: Click derecho → Formato → Números → Porcentaje
3. Crear línea de referencia:
   - Analytics → Línea de referencia → Celda
   - Valor: Campo `Meta OTD` (95)
   - Etiqueta: "Meta: 95%"
4. **Formato condicional:**
   - Color → Arrastra `OTD %`
   - Editar colores:
     - < 90: Rojo
     - 90-95: Amarillo
     - > 95: Verde

**Tarjeta 3: Lead Time Promedio**
1. Arrastra `Lead_Time_Dias` a **Texto**
2. Agregación: **Promedio (AVG)**
3. Formato: 1 decimal
4. Añadir etiqueta: "días"

**Tarjeta 4: Costo Total**
1. Arrastra `Costo Total` a **Texto**
2. Formato: Moneda (Euro) → €XXX,XXX.XX
3. **Color de fondo:** Verde claro

**Tarjeta 5: Rentabilidad**
1. Arrastra `Rentabilidad_EUR` a **Texto**
2. Agregación: **SUM**
3. Formato: Moneda

**Organización:**
- Disponer las 5 tarjetas horizontalmente
- Ajustar tamaños: 200px x 150px cada una
- Añadir títulos descriptivos

---

### Visualización 2: 🗺️ Mapa de Calor de Entregas por Región

**Objetivo:** Identificar regiones con problemas de OTD

#### Crear Hoja Nueva: "Mapa España"

1. **Crear Mapa:**
   - Arrastra `Lon_Destino` a **Columnas**
   - Arrastra `Lat_Destino` a **Filas**
   - Tableau detectará automáticamente coordenadas geográficas

2. **Configurar Marcas:**
   - Tipo de marca: **Círculo**
   - Tamaño: Arrastra `ID_Envio` (CNTD) → ajustar para que sea visible
   - Color: Arrastra `OTD %` 
     - Paleta: Rojo-Amarillo-Verde (divergente)
     - Centro en: 95%
     - Rango: 70% - 100%

3. **Añadir Detalles:**
   - Detalle: Arrastra `Ciudad_Destino`
   - Etiqueta: Arrastra `Ciudad_Destino` (solo mostrar para top 10 ciudades)

4. **Tooltips (información emergente):**
   ```
   Ciudad: <Ciudad_Destino>
   Región: <Region_Destino>
   Total Envíos: <CNTD(ID_Envio)>
   OTD: <OTD %> %
   Lead Time Promedio: <AVG(Lead_Time_Dias)> días
   ```

5. **Filtros:**
   - Añadir filtro: `Transportista` (mostrar control)
   - Añadir filtro: `Mes` (slider)

---

### Visualización 3: 📊 Ranking de Transportistas

**Objetivo:** Comparar desempeño de proveedores

#### Crear Hoja Nueva: "Transportistas"

1. **Tabla de Desempeño:**
   - **Filas:** `Transportista`
   - **Columnas:** 
     - `OTD %`
     - `AVG(Lead_Time_Dias)`
     - `Score_Desempeno`
     - `SUM(Costo_Envio_EUR)`

2. **Formato de Tabla:**
   - Tipo: **Tabla de texto**
   - Ordenar por: `Score_Desempeno` (descendente)

3. **Formato Condicional:**
   - **OTD %:**
     - Verde si > 95%
     - Rojo si < 90%
   - **Score_Desempeno:**
     - Barra de datos (verde)

4. **Añadir Gráfico de Barras:**
   - Crear hoja adicional: "Transportistas Barras"
   - **Filas:** `Transportista` (ordenado por Score)
   - **Columnas:** `Score_Desempeno`
   - Tipo: **Barra horizontal**
   - Color: Gradiente verde (mayor score = más oscuro)

5. **Combinar en Dashboard:**
   - Tabla a la izquierda (60% del espacio)
   - Gráfico de barras a la derecha (40%)

---

### Visualización 4: 📅 Evolución Temporal de OTD

**Objetivo:** Detectar tendencias y estacionalidad

#### Crear Hoja Nueva: "Tendencia Temporal"

1. **Gráfico de Línea Dual:**
   - **Columnas:** `Fecha_Envio` (agregado por MES)
   - **Filas (Eje Izquierdo):** `CNTD(ID_Envio)` → Tipo: Barra
   - **Filas (Eje Derecho):** `OTD %` → Tipo: Línea

2. **Configuración:**
   - Click derecho en `OTD %` → Eje dual
   - Formatear eje derecho: 0% - 100%

3. **Añadir Línea de Referencia:**
   - Analytics → Línea de Referencia
   - Valor: 95 (meta OTD)
   - Estilo: Línea punteada roja
   - Etiqueta: "Meta 95%"

4. **Colores:**
   - Barras: Azul
   - Línea OTD: Naranja (grosor 3)

5. **Añadir Filtro de Año/Trimestre:**
   - Filtro: `Trimestre`
   - Mostrar control deslizante

---

### Visualización 5: 💰 Análisis de Rentabilidad por Categoría

**Objetivo:** Identificar productos más/menos rentables

#### Crear Hoja Nueva: "Rentabilidad"

1. **Gráfico de Barras Horizontal:**
   - **Filas:** `Categoria_Producto`
   - **Columnas:** `SUM(Rentabilidad_EUR)`

2. **Ordenar:**
   - Por rentabilidad (descendente)

3. **Colores Condicionales:**
   - Verde si `Rentabilidad_EUR` > 0
   - Rojo si `Rentabilidad_EUR` < 0

4. **Añadir Línea de Referencia:**
   - Línea vertical en 0 (punto de equilibrio)

5. **Información Adicional:**
   - Tooltip: 
     ```
     Categoría: <Categoria_Producto>
     Rentabilidad: €<SUM(Rentabilidad_EUR)>
     Margen %: <AVG(Margen_Rentabilidad_Pct)>%
     Total Envíos: <CNTD(ID_Envio)>
     ```

---

### Visualización 6: 🚨 Matriz de Rutas Problemáticas

**Objetivo:** Identificar pares origen-destino con bajo OTD

#### Crear Hoja Nueva: "Matriz Rutas"

1. **Crear Tabla Cruzada:**
   - **Columnas:** `Ciudad_Destino`
   - **Filas:** `Ciudad_Origen`
   - **Marcas:** `OTD %` (color) + `CNTD(ID_Envio)` (tamaño)

2. **Configuración de Color:**
   - Paleta: Rojo-Verde
   - Invertida (rojo = bajo OTD)

3. **Filtrar:**
   - Solo mostrar rutas con mínimo 20 envíos
   - Crear filtro calculado:
     ```
     [Total Envíos Ruta] >= 20
     ```

4. **Resaltar:**
   - Usar acción de resaltado al hacer hover

---

## 🎨 Construcción del Dashboard Final

### Layout Recomendado (3 páginas)

#### Página 1: "Vista General"

**Estructura:**
```
┌─────────────────────────────────────────────────────────────┐
│  📊 DASHBOARD DE KPIs LOGÍSTICOS - IberiaExpress           │
├─────┬─────┬─────┬─────┬─────────────────────────────────────┤
│ 📈  │ 🎯  │ ⏱️  │ 💰  │ 💵                                  │
│Total│ OTD │Lead │Costo│Rentab.                             │
│Envíos│Rate│Time │Total│Total                               │
├─────┴─────┴─────┴─────┴─────────────────────────────────────┤
│                                                              │
│  🗺️ Mapa de España con OTD por Ciudad                      │
│                                                              │
│                                                              │
├────────────────────────────┬─────────────────────────────────┤
│                            │                                 │
│  📊 Ranking Transportistas │  📅 Evolución OTD Mensual      │
│                            │                                 │
└────────────────────────────┴─────────────────────────────────┘
```

**Pasos:**
1. Dashboard → Nuevo dashboard
2. Tamaño: Automático (o 1920x1080 para presentaciones)
3. Arrastrar hojas en este orden:
   - Fila 1: Las 5 tarjetas de KPIs (horizontal)
   - Fila 2: Mapa (70% del ancho) + Filtros (30% derecha)
   - Fila 3: Transportistas (50%) + Tendencia Temporal (50%)

#### Página 2: "Análisis Operacional"

**Estructura:**
```
┌─────────────────────────────────────────────────────────────┐
│  🔍 ANÁLISIS OPERACIONAL DETALLADO                          │
├─────────────────────────────┬───────────────────────────────┤
│                             │                               │
│  🚨 Matriz de Rutas         │  💰 Rentabilidad              │
│     Problemáticas           │     por Categoría             │
│                             │                               │
├─────────────────────────────┴───────────────────────────────┤
│                                                              │
│  📊 Tabla Detallada de Envíos (Top 100 más recientes)      │
│  [Filtrable por todos los campos]                           │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Página 3: "Análisis por Transportista" (Dashboard Dinámico)

**Estructura:**
```
┌─────────────────────────────────────────────────────────────┐
│  🚚 ANÁLISIS DE TRANSPORTISTA: [Filtro Dropdown]            │
├─────┬─────┬─────┬─────┬─────────────────────────────────────┤
│ OTD │Lead │Score│Costo│Envíos                              │
│ %   │Time │Desemp│Prom│Totales                             │
├─────┴─────┴─────┴─────┴─────────────────────────────────────┤
│                                                              │
│  📊 Distribución de Estados de Envío (Pie Chart)           │
│                                                              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  📅 OTD Mensual del Transportista vs. Promedio General     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎨 Estilo y Formato

### Paleta de Colores Corporativa

```css
Primario: #1E3A8A (Azul oscuro)
Secundario: #10B981 (Verde)
Alerta: #EF4444 (Rojo)
Advertencia: #F59E0B (Naranja)
Fondo: #F9FAFB (Gris claro)
Texto: #1F2937 (Gris oscuro)
```

### Aplicar en Tableau:

1. **Formato → Libro de trabajo**
   - Fuente: Arial o Segoe UI
   - Tamaño base: 11pt
   - Títulos: 14pt, Bold

2. **Colores personalizados:**
   - Editar colores → Crear nueva paleta
   - Nombrar: "IberiaExpress"
   - Añadir colores corporativos

3. **Formato de números:**
   - Moneda: €XXX,XXX.XX
   - Porcentajes: XX.X%
   - Enteros: XXX,XXX

---

## 🔧 Interactividad y Filtros

### Filtros Globales (Aplicar a todo el dashboard)

1. **Filtro de Fecha:**
   - Campo: `Fecha_Envio`
   - Tipo: Rango de fechas relativo
   - Por defecto: Últimos 3 meses
   - Mostrar: Control de fecha

2. **Filtro de Transportista:**
   - Tipo: Lista múltiple (casillas)
   - Por defecto: Todos seleccionados

3. **Filtro de Región:**
   - Tipo: Dropdown
   - Incluir opción "Todas"

### Acciones de Dashboard

#### Acción 1: Filtro por Mapa
1. Dashboard → Acciones → Agregar acción → Filtro
2. Hoja origen: "Mapa España"
3. Hojas destino: Todas las demás
4. Al seleccionar una ciudad, filtrar todo el dashboard

#### Acción 2: Highlight
1. Dashboard → Acciones → Agregar acción → Resaltar
2. Hover sobre transportista resalta todas sus métricas

#### Acción 3: URL Action (Opcional)
1. Crear enlace a sistema interno de tracking
2. Click en `ID_Envio` abre sistema externo

---

## 📱 Hacer Responsive

Para visualización en tablets/móviles:

1. Dashboard → Diseños de dispositivo
2. Añadir diseño: Tablet
3. Reordenar elementos verticalmente
4. Reducir tamaño de tarjetas

---

## 🚀 Publicación

### Opción 1: Tableau Public (Gratis)

1. Servidor → Tableau Public → Guardar en Tableau Public
2. Obtendrás URL para compartir
3. **Importante:** Datos serán públicos

### Opción 2: Tableau Server/Online (Empresa)

1. Servidor → Publicar libro
2. Seleccionar proyecto
3. Configurar permisos

### Opción 3: Exportar como PDF/Imagen

1. Dashboard → Exportar como PDF
2. Útil para presentaciones estáticas

---

## 📊 Métricas de Éxito del Dashboard

Tu dashboard será exitoso si responde:

✅ ¿Estamos cumpliendo la meta de OTD del 95%?  
✅ ¿Qué transportista tiene mejor desempeño?  
✅ ¿Qué rutas están causando más retrasos?  
✅ ¿Qué regiones necesitan atención inmediata?  
✅ ¿Cuál es la tendencia del OTD en el tiempo?  
✅ ¿Qué categorías son más rentables?  

---

## 🎓 Tips para Presentar en tu Portafolio

### Historia que Contar:

**"Identifiqué que el 70% de los retrasos se concentraban en solo 3 rutas específicas, permitiendo a la empresa enfocar esfuerzos de mejora y aumentar el OTD en 8 puntos porcentuales en 2 meses."**

### Capturas de Pantalla:

1. Dashboard completo
2. Zoom en mapa con tooltips visibles
3. Tabla de transportistas con formato condicional
4. Gráfico de tendencia temporal

### Video Demo (Loom/LinkedIn):

- 1-2 minutos
- Mostrar filtros interactivos
- Explicar insights clave
- Mencionar decisiones de negocio resultantes

---

## 🆘 Troubleshooting

### Problema: Mapa no se visualiza correctamente

**Solución:**
- Verificar que `Lat_Destino` y `Lon_Destino` sean tipo **Número (decimal)**
- Asegurar que no hay valores NULL
- Cambiar tipo de marca a "Círculo" o "Cuadrado"

### Problema: Colores no se ven bien

**Solución:**
- Editar paleta de colores
- Para OTD usar: Rojo-Amarillo-Verde (divergente)
- Centrar en 95%

### Problema: Dashboard lento

**Solución:**
- Limitar filtros a rangos razonables
- Usar extractos en lugar de conexión en vivo
- Agregar datos a nivel de día en lugar de hora

---

## 📚 Recursos Adicionales

- [Tableau Public Gallery](https://public.tableau.com/gallery/)
- [Makeover Monday](https://www.makeovermonday.co.uk/) - Inspiración de dashboards
- [Tableau Tim Series](https://www.youtube.com/c/TableauTim) - Tutoriales en YouTube

---

<div align="center">

**¡Tu Dashboard Está Listo para Impresionar! 🎉**

Si tienes dudas, consulta la documentación oficial de Tableau:  
[https://www.tableau.com/support](https://www.tableau.com/support)

</div>
