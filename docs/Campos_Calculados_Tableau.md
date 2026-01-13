# 📊 Campos Calculados para Tableau - Referencia Rápida

## 🎯 Campos Calculados Esenciales

### 1. OTD Porcentaje
```
Nombre: OTD %
Fórmula: SUM([OTD]) / COUNT([ID_Envio]) * 100
Tipo: Medida (decimal)
Formato: Número → Porcentaje (1 decimal)
```

### 2. Meta OTD
```
Nombre: Meta OTD
Fórmula: 95
Tipo: Medida (entero)
Uso: Línea de referencia en gráficos
```

### 3. Cumple Meta OTD
```
Nombre: Cumple Meta OTD
Fórmula: IF SUM([OTD]) / COUNT([ID_Envio]) >= 0.95 THEN "Sí" ELSE "No" END
Tipo: Dimensión (texto)
Uso: Filtros y formato condicional
```

### 4. Total Envíos
```
Nombre: Total Envíos
Fórmula: COUNTD([ID_Envio])
Tipo: Medida (entero)
Formato: Número (separador de miles)
```

### 5. Costo Total
```
Nombre: Costo Total
Fórmula: SUM([Costo_Envio_EUR])
Tipo: Medida (decimal)
Formato: Moneda → Euro (€)
```

### 6. Rentabilidad Total
```
Nombre: Rentabilidad Total
Fórmula: SUM([Rentabilidad_EUR])
Tipo: Medida (decimal)
Formato: Moneda → Euro (€)
```

### 7. Lead Time Promedio
```
Nombre: Lead Time Promedio
Fórmula: AVG([Lead_Time_Dias])
Tipo: Medida (decimal)
Formato: Número (1 decimal) + etiqueta "días"
```

### 8. Envíos Entregados
```
Nombre: Envíos Entregados
Fórmula: COUNTD(IF [Estado] = "Entregado" THEN [ID_Envio] END)
Tipo: Medida (entero)
```

### 9. Tasa de Devolución
```
Nombre: Tasa Devolución %
Fórmula: SUM([Es_Devolucion]) / COUNT([ID_Envio]) * 100
Tipo: Medida (decimal)
Formato: Porcentaje (2 decimales)
```

### 10. Color OTD (para formato condicional)
```
Nombre: Color OTD
Fórmula: IF [OTD %] >= 95 THEN "Verde"
         ELSEIF [OTD %] >= 90 THEN "Amarillo"
         ELSE "Rojo"
         END
Tipo: Dimensión (texto)
Uso: Asignar colores en tarjetas de KPIs
```

---

## 🎨 Paleta de Colores Corporativa

### Configurar Colores Personalizados

1. **Editar Colores → Nueva Paleta Personalizada**
2. **Nombre:** IberiaExpress Logística

**Colores HEX:**
```
Primario:      #1E3A8A  (Azul oscuro)
Secundario:    #10B981  (Verde éxito)
Alerta:        #EF4444  (Rojo)
Advertencia:   #F59E0B  (Naranja)
Fondo claro:   #F9FAFB  (Gris claro)
Texto:         #1F2937  (Gris oscuro)
```

### Aplicar Colores a OTD

**Asignar colores basados en campo `Color OTD`:**
- Verde (#10B981): OTD ≥ 95%
- Amarillo (#F59E0B): OTD 90-95%
- Rojo (#EF4444): OTD < 90%

---

## 📏 Formato de Números

### Configuración Recomendada

**Moneda (Euro):**
```
Formato: Moneda
Símbolo: €
Decimales: 2
Separador de miles: Sí
Ejemplo: €95,331.42
```

**Porcentaje:**
```
Formato: Porcentaje
Decimales: 1 (para KPIs) o 2 (para tablas)
Ejemplo: 95.5%
```

**Enteros con separadores:**
```
Formato: Número
Decimales: 0
Separador de miles: Sí
Ejemplo: 10,000
```

**Decimales (1 lugar):**
```
Formato: Número
Decimales: 1
Ejemplo: 3.5 días
```

---

## 🗺️ Configuración de Mapas

### Mapa de España con OTD

**Pasos:**
1. Arrastra `Lon_Destino` a Columnas
2. Arrastra `Lat_Destino` a Filas
3. Tableau detecta coordenadas automáticamente

**Marcas:**
- **Tipo:** Círculo
- **Tamaño:** Arrastra `COUNTD(ID_Envio)` → Ajustar rango (pequeño a grande)
- **Color:** Arrastra `OTD %`
  - Paleta: Rojo-Amarillo-Verde (divergente)
  - Centro: 95%
  - Rango: 70% - 100%
- **Detalle:** Arrastra `Ciudad_Destino`
- **Etiqueta:** `Ciudad_Destino` (solo top 10 ciudades)

**Tooltips:**
```html
<b><Ciudad_Destino></b>
Región: <Region_Destino>
────────────────────────
Total Envíos: <CNTD(ID_Envio)>
OTD: <OTD %> %
Lead Time: <AVG(Lead_Time_Dias)> días
Costo Promedio: €<AVG(Costo_Envio_EUR)>
```

---

## 📊 Tabla de Transportistas

### Configuración

**Filas:** `Transportista`  
**Ordenar por:** `Score_Desempeno` (descendente)

**Columnas (métricas):**

1. **Total Envíos**
   - Fórmula: `COUNTD([ID_Envio])`
   - Formato: Número (separador de miles)

2. **OTD %**
   - Fórmula: `SUM([OTD]) / COUNT([ID_Envio]) * 100`
   - Formato: Porcentaje (1 decimal)
   - Color condicional:
     - Verde si ≥ 95%
     - Rojo si < 90%

3. **Lead Time Promedio**
   - Fórmula: `AVG([Lead_Time_Dias])`
   - Formato: Número (1 decimal)

4. **Score Desempeño**
   - Campo: `Score_Desempeno`
   - Agregación: FIRST
   - Formato: Número (2 decimales)
   - Barra de datos: Verde (mayor = mejor)

5. **Costo Promedio**
   - Fórmula: `AVG([Costo_Envio_EUR])`
   - Formato: Moneda (€)

---

## 📈 Gráfico de Tendencia Temporal

### Gráfico de Línea Dual (Eje Doble)

**Configuración:**

**Columnas:** `Fecha_Envio` (agregado por MES)

**Filas (Eje Izquierdo - Barras):**
- `COUNTD([ID_Envio])` → Total de envíos
- Color: Azul (#1E3A8A)
- Tipo de marca: Barra

**Filas (Eje Derecho - Línea):**
- `OTD %`
- Color: Naranja (#F59E0B)
- Tipo de marca: Línea (grosor 3)
- Click derecho → Eje dual

**Línea de Referencia:**
- Analytics → Línea de referencia
- Valor: 95 (Meta OTD)
- Estilo: Línea punteada roja
- Etiqueta: "Meta 95%"

**Formato Eje Derecho:**
- Rango fijo: 0% - 100%
- Título: "OTD %"

---

## 💰 Gráfico de Rentabilidad por Categoría

### Barras Horizontales con Color Condicional

**Filas:** `Categoria_Producto` (ordenado por Rentabilidad)  
**Columnas:** `SUM([Rentabilidad_EUR])`

**Colores:**
- Verde (#10B981): Rentabilidad > 0
- Rojo (#EF4444): Rentabilidad < 0

**Línea de Referencia:**
- Línea vertical en 0 (punto de equilibrio)
- Color: Gris oscuro

**Tooltips:**
```html
<b><Categoria_Producto></b>
────────────────────────
Rentabilidad: €<SUM(Rentabilidad_EUR)>
Margen %: <AVG(Margen_Rentabilidad_Pct)>%
Total Envíos: <CNTD(ID_Envio)>
Tasa Devolución: <AVG(Es_Devolucion) * 100>%
```

---

## 🔧 Filtros Globales Recomendados

### 1. Filtro de Fecha
```
Campo: Fecha_Envio
Tipo: Rango de fechas relativo
Por defecto: Últimos 3 meses
Mostrar: Control de fecha (slider)
Aplicar a: Todas las hojas del dashboard
```

### 2. Filtro de Transportista
```
Campo: Transportista
Tipo: Lista múltiple (casillas de verificación)
Por defecto: Todos seleccionados
Mostrar: Lista en dashboard (panel derecho)
Aplicar a: Todas las hojas excepto Ranking de Transportistas
```

### 3. Filtro de Región
```
Campo: Region_Destino
Tipo: Dropdown (lista desplegable)
Incluir opción: "Todas"
Aplicar a: Mapa y tabla de rutas
```

### 4. Filtro de Estado
```
Campo: Estado
Tipo: Lista múltiple
Por defecto: Solo "Entregado" (para KPIs principales)
Aplicar a: Hoja de análisis detallado
```

---

## 🎨 Acciones de Dashboard

### Acción 1: Filtro por Selección en Mapa
```
Nombre: Filtrar por Ciudad
Origen: Hoja "Mapa España"
Destino: Todas las hojas del dashboard
Tipo: Filtro
Ejecutar en: Seleccionar (click)
Limpiar selección: Menú → Excluir todos los valores
```

### Acción 2: Resaltado (Highlight)
```
Nombre: Resaltar Transportista
Origen: Cualquier hoja
Destino: Todas las hojas
Tipo: Resaltar
Ejecutar en: Hover (pasar el mouse)
Campos: Transportista
```

### Acción 3: URL Action (Opcional)
```
Nombre: Ver Detalle de Envío
Origen: Tabla detallada
Campo: ID_Envio
URL: https://tracking.tu-sistema.com/<ID_Envio>
Ejecutar en: Menú (click derecho)
```

---

## 📱 Diseño Responsive

### Para Tablets (768px x 1024px)

**Layout vertical:**
1. KPIs (5 tarjetas en 2 filas)
2. Mapa (ancho completo)
3. Gráfico de transportistas (ancho completo)
4. Gráfico temporal (ancho completo)

**Ajustes:**
- Reducir tamaño de fuente: 10pt → 9pt
- Tarjetas de KPIs: 150px x 120px
- Ocultar leyendas redundantes

---

## 💡 Tips de Rendimiento

### Optimizar Dashboard Lento

1. **Usar Extractos:** File → Extract Data (actualizar diariamente)
2. **Filtros de Contexto:** Click derecho en filtro → Agregar a contexto
3. **Ocultar Hojas No Usadas:** Click derecho → Ocultar
4. **Limitar Marcas en Mapa:** Filtrar ciudades con mínimo 50 envíos
5. **Agregar Datos:** Usar MONTH(Fecha) en lugar de DAY(Fecha) para tendencias

---

## 📚 Recursos Rápidos

**Atajos de Teclado:**
- `Ctrl + W`: Nueva hoja
- `Ctrl + D`: Duplicar hoja
- `Ctrl + M`: Nueva medida calculada
- `F7`: Ver como presentación (modo fullscreen)

**Exportar Dashboard:**
- PDF: Dashboard → Exportar como PDF
- Imagen: Dashboard → Exportar como Imagen (PNG)
- PowerPoint: File → Export as PowerPoint

---

<div align="center">

**¡Con estos campos calculados tu dashboard será profesional! 🎨**

Para guía completa, consulta: `docs/Guia_Tableau.md`

</div>
