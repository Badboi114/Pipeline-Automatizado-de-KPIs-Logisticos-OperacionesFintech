# 🚀 Guía de Inicio Rápido

## ⚡ Ejecutar el Proyecto en 3 Pasos

### 1️⃣ Instalar Dependencias

```bash
pip install -r requirements.txt
```

**Paquetes necesarios:**
- pandas
- numpy
- matplotlib
- seaborn

---

### 2️⃣ Ejecutar el Pipeline

**Opción A: Pipeline Completo (Recomendado)**

```bash
cd scripts
python run_pipeline.py
```

Selecciona opción `1` en el menú interactivo.

**Opción B: Ejecución Manual Paso a Paso**

```bash
# Paso 1: Generar datos
python scripts/01_generar_datos_envios.py

# Paso 2: Calcular KPIs
python scripts/02_etl_calculo_kpis.py

# Paso 3: Análisis exploratorio
python scripts/03_analisis_exploratorio.py
```

---

### 3️⃣ Visualizar en Tableau

1. Abre **Tableau Desktop**
2. Conectar → Archivo de texto
3. Selecciona: `output/envios_con_kpis.csv`
4. Sigue las instrucciones en `docs/Guia_Tableau.md`

---

## 📁 Archivos Generados

Después de ejecutar el pipeline:

```
data/
  └── envios_raw.csv          # 10,000 envíos crudos

output/
  └── envios_con_kpis.csv     # Datos con KPIs calculados (listo para Tableau)
```

---

## 🎯 KPIs Calculados

✅ **OTD (On-Time Delivery):** % de entregas a tiempo  
✅ **Lead Time:** Días reales de entrega  
✅ **Coste por KM:** Eficiencia de rutas  
✅ **Score de Transportistas:** Ranking de desempeño  
✅ **Rentabilidad:** Margen por envío  

---

## 🆘 Problemas Comunes

### Error: ModuleNotFoundError

**Solución:**
```bash
pip install pandas numpy matplotlib seaborn
```

### Error: FileNotFoundError

**Causa:** Ejecutaste desde carpeta incorrecta  
**Solución:** Navega a la carpeta raíz del proyecto

### Datos no se generan

**Solución:** Verifica permisos de escritura en carpetas `data/` y `output/`

---

## 📚 Documentación Completa

- **README.md:** Documentación completa del proyecto
- **docs/Guia_Tableau.md:** Tutorial paso a paso para dashboard
- **docs/Como_Presentar_Portfolio.md:** Cómo mostrar este proyecto

---

## 💡 Próximos Pasos

1. ✅ Ejecutar pipeline (Ya hecho!)
2. 📊 Crear dashboard en Tableau
3. 🎨 Tomar capturas de pantalla
4. 📝 Publicar en LinkedIn/Portfolio
5. 🚀 Compartir con reclutadores

---

## 🎓 Para tu Portafolio

**Título Impactante:**  
*"Optimización de la Última Milla: Reduje costos operativos visualizando cuellos de botella"*

**Storytelling:**
1. **Problema:** Empresa con retrasos y sobrecostos
2. **Solución:** Pipeline automatizado de KPIs
3. **Resultado:** Identificación de 3 rutas problemáticas (70% de retrasos)
4. **Impacto:** €69k/año de ahorro proyectado

---

<div align="center">

**¿Necesitas ayuda?**  
Consulta README.md o las guías en docs/

**¡Tu proyecto está listo para impresionar! 🎉**

</div>
