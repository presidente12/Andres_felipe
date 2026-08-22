# ✈️ Sistema de Visualización de Datos & Business Intelligence — Aeronáutica Civil de Colombia

> **Aplicación Web Funcional y Profesional para el Análisis y Visualización del Transporte Aéreo Comercial en Colombia (2020–2026)**  
> Desarrollada para la actividad académica del caso de estudio de la Aeronáutica Civil de Colombia.

---

## 🎓 Metadatos Académicos

- **Estudiante:** **ANDRES FELIPE TEJEDOR FIGUEROA**
- **Docente:** **MG. ANDREW ARNEDO PERTUZ**
- **Institución:** **Corporación Universitaria Rafael Núñez (CURN)**
- **Programa:** **Especialización en Analítica de Datos**
- **Año:** **2026**

---

## 🌟 Características Principales

1. **Aplicación Web 100% Funcional**:
   - Procesamiento de la base de datos real oficial de **455.787 registros**.
   - Cero datos ficticios o simulados: todas las métricas, KPIs y gráficos se calculan directamente desde los datos.
2. **Dashboard Ejecutivo Multidimensional**:
   - Filtros dinámicos e interactivos por **Año (2020–2026)**, **Mes**, **Tráfico (N/I/E)**, **Tipo de Vuelo (R/T/C/A)**, **Aerolínea**, **Ciudades Origen/Destino** y **Países**.
   - KPIs dinámicos que se recalculan en tiempo real según los filtros activos.
   - 10+ visualizaciones interactivas (Evolución anual, serie mensual continua, cuota de mercado, distribución modal, rankings O-D).
3. **Auditoría de Calidad de Datos**:
   - Matriz de **10 Reglas de Calidad** auditadas con detección y tratamiento de 52 nulos en pasajeros, 70 duplicados, tipado numérico y corrección de escalas decimales de año.
4. **Pipeline ETL y Variables Derivadas**:
   - Arquitectura desacoplada **Extracción → Transformación → Carga** con almacenamiento columnar en Parquet y base de datos SQLite indexada.
   - **6 Variables Derivadas Estratégicas:** `Mes_Nombre`, `Periodo_Año_Mes`, `Ruta_IATA`, `Ruta_Ciudad`, `Carga_Ton`, `Categoria_Movilidad`.
5. **Análisis Exploratorio (EDA) & Storyboard**:
   - Respuestas cuantitativas a **8 Preguntas de Negocio** basadas en la evidencia real.
   - **Storyboard Ejecutivo** estructurado en 5 niveles de decisión gerencial.
6. **Informe Técnico Oficial Integrado**:
   - Informe académico completo estructurado en **Portada**, **Parte I**, **Parte II**, **Parte III**, **Parte IV** y **Conclusiones**.
   - Reactivo a los datos y exportable a **Word (.docx)** e imprimible en **PDF**.
7. **Explorador Tabular de Datos**:
   - Navegación paginada de los 455.787 registros con búsqueda libre, ordenamiento multivariable y exportación a **CSV**.

---

## 🚀 Instrucciones de Ejecución

### Opción 1: En 1 Clic (Recomendado en Windows)
Haz doble clic sobre el archivo:
```bash
iniciar_aplicacion.bat
```
El servidor se iniciará automáticamente y abrirá la aplicación en tu navegador web en:  
👉 **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

### Opción 2: Mediante Consola / Terminal
```bash
# 1. Instalar dependencias si es necesario
pip install -r requirements.txt

# 2. Ejecutar la aplicación
python run.py
```

---

## 🏛️ Estructura del Proyecto

```
d:\proyectos\otro-proyecto\
├── app/
│   ├── __init__.py
│   ├── main.py              # Servidor FastAPI y endpoints REST
│   ├── database.py          # Consultas SQLite indexadas de alto rendimiento
│   ├── etl_engine.py        # Pipeline de extracción, 10 reglas y 6 variables derivadas
│   ├── analytics.py         # Modelado analítico, diccionario, KPIs y EDA
│   └── report_data.py       # Estructura oficial del Informe Técnico
├── static/
│   ├── index.html           # Interfaz web unificada y moderna
│   ├── css/
│   │   └── styles.css       # Sistema de diseño, glassmorphism y print styles
│   └── js/
│       ├── app.js           # Orquestador general y enrutador SPA
│       ├── charts.js        # Gestor de gráficos Chart.js
│       ├── dashboard.js     # Lógica de filtros y KPIs reactivos
│       ├── quality.js       # Visualización de reglas de calidad
│       ├── eda.js           # Preguntas de negocio y storyboard
│       ├── report.js        # Renderizado del informe técnico integrado
│       └── datatable.js     # Explorador tabular con paginación
├── data/
│   ├── raw/                 # Archivo Excel oficial
│   └── processed/           # SQLite DB y Parquet procesado
├── scripts/
│   └── export_docs.py       # Generador de informe Word (.docx)
├── requirements.txt         # Dependencias del proyecto
├── iniciar_aplicacion.bat   # Lanzador en un clic
└── run.py                   # Script principal de ejecución
```

---

## 📊 Métricas Maestras del Dataset (2020–2026)

- **Total Registros:** `455.787`
- **Total Pasajeros:** `28.985.163`
- **Total Carga y Correo:** `23.784,47 Toneladas (23.784.479,91 Kg)`
- **Aerolíneas Activas:** `168`
- **Rutas Únicas (Pares O-D):** `13.652`
- **Aeropuertos de Origen / Destino:** `1.227 / 1.231`
