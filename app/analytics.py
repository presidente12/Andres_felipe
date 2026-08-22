"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
MÓDULO DE MODELADO ANALÍTICO, DICCIONARIO, KPIs, EDA Y REGLAS DE NEGOCIO
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
Docente: MG. ANDREW ARNEDO PERTUZ
Institución: Corporación Universitaria Rafael Núñez
================================================================================
"""

from typing import Dict, Any, List

def get_data_dictionary() -> List[Dict[str, Any]]:
    """Retorna la tabla completa del diccionario de datos oficial suministrado."""
    return [
        {
            "columna": "Año",
            "campo_api": "a_o",
            "tipo_dato": "Número (Entero)",
            "escala": "Intervalo",
            "clasificacion": "Dimensión Temporal",
            "descripcion": "Año de la información a registrar (formato YYYY). Rango analizado: 2020 a 2026.",
            "utilidad_dashboard": "Permite segmentar y analizar la evolución histórica interanual, comparar tasas de crecimiento y evaluar el impacto macroeconómico y la recuperación pospandemia."
        },
        {
            "columna": "Número de Mes",
            "campo_api": "n_mero_de_mes",
            "tipo_dato": "Número (Entero)",
            "escala": "Discreta / Ordinal",
            "clasificacion": "Dimensión Temporal",
            "descripcion": "Mes de la información a registrar (formato MM, valores del 1 al 12).",
            "utilidad_dashboard": "Facilita la detección de patrones de estacionalidad, temporadas altas (vacaciones, fin de año, Semana Santa) y planificación de turnos de controladores."
        },
        {
            "columna": "Sigla Empresa",
            "campo_api": "sigla_empresa",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Operacional",
            "descripcion": "Sigla OACI con la cual se identifica formalmente la empresa aérea ante la Aeronáutica Civil (ej. AVA, CMP, SAT, ARE, NSE).",
            "utilidad_dashboard": "Código único de alta densidad para indexación, cruces rápidos en bases de datos y filtrado de operadores."
        },
        {
            "columna": "Nombre",
            "campo_api": "nombre",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Operacional",
            "descripcion": "Nombre oficial o razón social que identifica la empresa operadora ante la Unidad Administrativa Especial de Aeronáutica Civil.",
            "utilidad_dashboard": "Visualización clara en rankings ejecutivos, análisis de cuota de mercado (Market Share) y concentración de operadores."
        },
        {
            "columna": "Origen",
            "campo_api": "origen",
            "tipo_dato": "Texto (String 3 letras)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Corresponde a la sigla IATA oficial del aeropuerto donde se origina el trayecto (ej. BOG, MDE, CLO, CTG).",
            "utilidad_dashboard": "Identificación de nodos emisores de tráfico aéreo y cálculo de densidad en la red nacional e internacional."
        },
        {
            "columna": "Nombre Origen",
            "campo_api": "nombre_origen",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Nombre formal de la terminal aérea o aeropuerto de origen (ej. ELDORADO, JOSE MARIA CORDOVA, RAFAEL NUÑEZ).",
            "utilidad_dashboard": "Etiquetado comprensible para reportes directivos y análisis de capacidad de pistas y terminales aeroportuarias."
        },
        {
            "columna": "Ciudad Origen",
            "campo_api": "ciudad_origen",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Ciudad donde se localiza el aeropuerto de origen del trayecto aéreo.",
            "utilidad_dashboard": "Análisis de demanda de transporte a nivel urbano y regional; evaluación de conectividad territorial en Colombia."
        },
        {
            "columna": "Pais Origen",
            "campo_api": "pais_origen",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "País donde se ubica el aeropuerto emisor del vuelo.",
            "utilidad_dashboard": "Segmentación macrogeográfica del flujo de entrada y análisis de los principales emisores internacionales."
        },
        {
            "columna": "Destino",
            "campo_api": "destino",
            "tipo_dato": "Texto (String 3 letras)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Corresponde a la sigla IATA del aeropuerto donde finaliza el trayecto del vuelo.",
            "utilidad_dashboard": "Identificación de nodos receptores y cálculo de conectividad en pares origen-destino."
        },
        {
            "columna": "Nombre Destino",
            "campo_api": "nombre_destino",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Nombre oficial de la infraestructura aeroportuaria receptora del trayecto.",
            "utilidad_dashboard": "Información detallada para directores de terminales y evaluación de infraestructura receptora."
        },
        {
            "columna": "Ciudad Destino",
            "campo_api": "ciudad_destino",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "Ciudad donde se encuentra el aeropuerto receptor del trayecto.",
            "utilidad_dashboard": "Evaluación de polos de atracción turística, centros de negocios y demanda receptiva nacional e internacional."
        },
        {
            "columna": "Pais Destino",
            "campo_api": "pais_destino",
            "tipo_dato": "Texto (String)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Geográfica",
            "descripcion": "País donde se localiza la terminal de llegada.",
            "utilidad_dashboard": "Monitoreo de relaciones bilaterales de aviación civil y principales destinos del turismo y comercio exterior."
        },
        {
            "columna": "Tráfico (N/I)",
            "campo_api": "tr_fico_n_i",
            "tipo_dato": "Texto (Categórico)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Operacional",
            "descripcion": "Modalidad territorial del trayecto: 'N' para Nacional, 'I' para Internacional, 'E' para Especial.",
            "utilidad_dashboard": "Filtrado estructural del sistema aeroportuario; segmentación de políticas aduaneras, migratorias y de conectividad interna."
        },
        {
            "columna": "Tipo Vuelo",
            "campo_api": "tipo_vuelo",
            "tipo_dato": "Texto (Categórico)",
            "escala": "Nominal",
            "clasificacion": "Dimensión Operacional",
            "descripcion": "Determina el tipo de operación entre el par de ciudades: 'R' (Regular), 'T' (Taxi Aéreo), 'C' (Charter), 'A' (Adicional).",
            "utilidad_dashboard": "Evaluación del modelo de servicio comercial vs aviación no regular y de fletamento; monitoreo de estacionalidad turística."
        },
        {
            "columna": "Pasajeros",
            "campo_api": "pasajeros",
            "tipo_dato": "Número (Entero)",
            "escala": "Razón",
            "clasificacion": "Medida Cuantitativa",
            "descripcion": "Total de pasajeros comerciales remunerados transportados en el trayecto (incluye tarifas comerciales, fidelidad y promociones; excluye infantes sin asiento y tripulación).",
            "utilidad_dashboard": "Métrica principal de movilidad de personas; cálculo de factores de ocupación, flujos por corredor y demanda agregada."
        },
        {
            "columna": "Carga_Correo (Kg)",
            "campo_api": "carga_correo_kg",
            "tipo_dato": "Número (Decimal/Float)",
            "escala": "Razón",
            "clasificacion": "Medida Cuantitativa",
            "descripcion": "Total de carga de pago y correspondencia oficial transportada en el trayecto, reportada en kilogramos (Kg).",
            "utilidad_dashboard": "Indicador líder de logística aérea, exportaciones de perecederos (flores, frutas), comercio electrónico e integración regional."
        }
    ]

def get_derived_variables() -> List[Dict[str, Any]]:
    """Retorna las especificaciones de las 6 variables derivadas."""
    return [
        {
            "id": "VD-01",
            "nombre": "Mes_Nombre",
            "formula": "MAP(Número de Mes, {1:'Enero', 2:'Febrero', ..., 12:'Diciembre'})",
            "tipo_dato": "Texto (String)",
            "variables_fuente": ["Número de Mes"],
            "utilidad": "Facilita la lectura y presentación en gráficos de barras y ejes temporales sin necesidad de traducción mental del número de mes."
        },
        {
            "id": "VD-02",
            "nombre": "Periodo_Año_Mes",
            "formula": "CONCAT(Año, '-', LPAD(Número de Mes, 2, '0'))",
            "tipo_dato": "Texto / Clave Temporal (YYYY-MM)",
            "variables_fuente": ["Año", "Número de Mes"],
            "utilidad": "Permite construir series de tiempo cronológicas continuas de alta granularidad (79 periodos mensuales de 2020 a 2026)."
        },
        {
            "id": "VD-03",
            "nombre": "Ruta_IATA",
            "formula": "CONCAT(Origen, ' → ', Destino)",
            "tipo_dato": "Texto (Código O-D)",
            "variables_fuente": ["Origen", "Destino"],
            "utilidad": "Identificador clave para análisis de densidad de pares origen-destino, cálculo de tráfico bidireccional y matriz de conectividad."
        },
        {
            "id": "VD-04",
            "nombre": "Ruta_Ciudad",
            "formula": "CONCAT(Ciudad Origen, ' → ', Ciudad Destino)",
            "tipo_dato": "Texto (Geográfico)",
            "variables_fuente": ["Ciudad Origen", "Ciudad Destino"],
            "utilidad": "Etiqueta comprensible para directivos y tomadores de decisiones que no memorizan la totalidad de códigos aeroportuarios IATA."
        },
        {
            "id": "VD-05",
            "nombre": "Carga_Ton",
            "formula": "Carga_Correo (Kg) / 1000.0",
            "tipo_dato": "Número (Float - 4 decimales)",
            "variables_fuente": ["Carga_Correo (Kg)"],
            "utilidad": "Estandarización a Toneladas Métricas para evitar cifras de 8 dígitos en gráficos y facilitar la comparación macroeconómica."
        },
        {
            "id": "VD-06",
            "nombre": "Categoria_Movilidad",
            "formula": "IF Pax == 0 THEN 'Solo Carga' ELSE IF Pax < 20 THEN 'Baja' ELSE IF Pax <= 100 THEN 'Media' ELSE 'Alta Densidad'",
            "tipo_dato": "Texto (Categórico Ordinal)",
            "variables_fuente": ["Pasajeros"],
            "utilidad": "Segmentación automática de vuelos según capacidad y modelo de aeronave (cabina ancha, regional o vuelos cargueros puros)."
        }
    ]

def get_kpi_definitions() -> List[Dict[str, Any]]:
    """Retorna las fichas técnicas detalladas de los indicadores estratégicos."""
    return [
        {
            "id": "KPI-01",
            "codigo": "VTPM",
            "nombre": "Volumen Total de Pasajeros Movilizados",
            "objetivo": "Medir la demanda agregada de transporte aéreo de personas en el territorio nacional e internacional.",
            "formula": "SUM(Pasajeros)",
            "variables": ["Pasajeros"],
            "unidad": "Pasajeros (Pax)",
            "periodicidad": "Mensual / Anual",
            "utilidad_decisiones": "Dimensionar la infraestructura aeroportuaria requerida, planificar salas de abordaje, filtros de seguridad y evaluar el dinamismo del turismo y comercio.",
            "valor_global": "28,985,163 Pax",
            "meta_referencia": "Recuperación > 100% frente a niveles prepandemia"
        },
        {
            "id": "KPI-02",
            "codigo": "TCCT",
            "nombre": "Tonelaje Total de Carga y Correo Transportado",
            "objetivo": "Monitorear la actividad logística y de comercio exterior soportada por el modo aéreo.",
            "formula": "SUM(Carga_Ton) = SUM(Carga_Correo_Kg) / 1000",
            "variables": ["Carga_Correo (Kg)"],
            "unidad": "Toneladas Métricas (Ton)",
            "periodicidad": "Mensual / Anual",
            "utilidad_decisiones": "Planificar bodegas de carga, terminales de frío en aeropuertos clave (ej. flores en Rionegro y Bogotá) y optimizar cadenas de suministro.",
            "valor_global": "23,784.47 Ton (23,784,479.91 Kg)",
            "meta_referencia": "Crecimiento sostenido interanual > 5%"
        },
        {
            "id": "KPI-03",
            "codigo": "IOA",
            "nombre": "Intensidad de Operaciones Aéreas (Registros de Vuelo)",
            "objetivo": "Cuantificar la oferta de vuelos y el volumen de trayectos gestionados en el espacio aéreo colombiano.",
            "formula": "COUNT(Registros_Vuelo)",
            "variables": ["Sigla Empresa", "Origen", "Destino", "Fecha"],
            "unidad": "Operaciones / Vuelos Registrados",
            "periodicidad": "Diaria / Mensual / Anual",
            "utilidad_decisiones": "Gestionar el espacio aéreo por parte del Centro de Control de Tráfico Aéreo (CTA), asignación de slots y control de saturación de pistas.",
            "valor_global": "455,787 Operaciones",
            "meta_referencia": "Monitoreo de capacidad sin exceder límites de congestión"
        },
        {
            "id": "KPI-04",
            "codigo": "ICO",
            "nombre": "Índice de Diversidad y Concentración de Operadores",
            "objetivo": "Monitorear la competencia y la pluralidad de aerolíneas que prestan servicios comerciales.",
            "formula": "COUNT(DISTINCT Nombre_Empresa)",
            "variables": ["Nombre", "Sigla Empresa"],
            "unidad": "Empresas Aéreas Activas",
            "periodicidad": "Anual / Mensual",
            "utilidad_decisiones": "Evaluar la competencia en el mercado aeronáutico, prevenir monopolios de facto y promover la entrada de nuevos operadores low-cost y regionales.",
            "valor_global": "168 Aerolíneas (161 Siglas OACI)",
            "meta_referencia": "Preservar > 30 operadores activos regulares y no regulares"
        },
        {
            "id": "KPI-05",
            "codigo": "ICR",
            "nombre": "Índice de Conectividad de Red (Rutas Operadas)",
            "objetivo": "Medir la capilaridad y alcance geográfico de la red aeroportuaria conectada.",
            "formula": "COUNT(DISTINCT Ruta_IATA)",
            "variables": ["Origen", "Destino"],
            "unidad": "Pares Origen-Destino (Rutas Únicas)",
            "periodicidad": "Anual",
            "utilidad_decisiones": "Identificar regiones aisladas o subconectadas, diseñar incentivos para nuevas rutas sociales y fomentar la descentralización del hub Bogotá.",
            "valor_global": "13,652 Rutas Únicas",
            "meta_referencia": "Ampliación de conectividad a zonas de frontera y turísticas"
        },
        {
            "id": "KPI-06",
            "codigo": "RECV",
            "nombre": "Ratio de Eficiencia de Carga por Operación",
            "objetivo": "Medir el aprovechamiento de capacidad de carga promedio por vuelo.",
            "formula": "SUM(Carga_Correo_Kg) / COUNT(Vuelos)",
            "variables": ["Carga_Correo (Kg)", "Registros"],
            "unidad": "Kg / Operación",
            "periodicidad": "Mensual",
            "utilidad_decisiones": "Evaluar el uso eficiente de bodegas en aeronaves mixtas de pasajeros y cargueros puros.",
            "valor_global": "52.18 Kg / Operación",
            "meta_referencia": "Optimización del factor de ocupación de bodegas"
        }
    ]

def get_user_profiles() -> List[Dict[str, Any]]:
    """Retorna los 4 perfiles de usuarios identificados."""
    return [
        {
            "perfil": "1. Directivos y Alta Gerencia (Aerocivil & Ministerio de Transporte)",
            "rol": "Toma de decisiones de política pública, convenios bilaterales y concesiones aeroportuarias.",
            "informacion_requerida": "KPIs macroeconómicos consolidados, evolución histórica interanual, cuota de mercado por aerolínea y distribución del tráfico nacional vs internacional.",
            "decisiones_clave": [
                "Aprobación de nuevas rutas internacionales y acuerdos de cielos abiertos.",
                "Priorización de inversiones de capital (CAPEX) en infraestructura y ampliación de pistas.",
                "Estrategias de fomento para la aviación regional y subsidios a zonas no interconectadas."
            ]
        },
        {
            "perfil": "2. Analistas de Datos y Estadística Aeronáutica",
            "rol": "Modelado predictivo, detección de anomalías, calidad del dato y reportería regulatoria.",
            "informacion_requerida": "Dataset desagregado a nivel de vuelo, matrices O-D, métricas de calidad de datos, nulos, duplicados y distribución por modalidad.",
            "decisiones_clave": [
                "Ajuste en los pipelines de ingesta y validación de reportes de las aerolíneas.",
                "Publicación de boletines estadísticos oficiales y respuesta a requerimientos del DANE/OACI.",
                "Detección de patrones anómalos de tráfico y calibración de modelos de proyección."
            ]
        },
        {
            "perfil": "3. Responsables de Planificación Aeroportuaria y Rutas",
            "rol": "Optimización de la red de conectividad y gestión de capacidades terminales.",
            "informacion_requerida": "Volúmenes de pasajeros y carga por corredor O-D, estacionalidad mensual y demanda en aeropuertos secundarios.",
            "decisiones_clave": [
                "Asignación de slots y horarios de despegue/aterrizaje en aeropuertos congestionados (ej. El Dorado).",
                "Dimensionamiento de terminales de pasajeros, salas de embarque y plataformas de carga.",
                "Estudios de factibilidad para la apertura de nuevas rutas comerciales."
            ]
        },
        {
            "perfil": "4. Responsables de Operaciones y Control de Tráfico Aéreo (ATC)",
            "rol": "Gestión táctica de la capacidad del espacio aéreo y seguridad operacional.",
            "informacion_requerida": "Número de operaciones por tipo de vuelo (regular, charter, taxi aéreo), aeropuertos más congestionados y estacionalidad diaria/mensual.",
            "decisiones_clave": [
                "Dotación de personal y turnos para controladores de tránsito aéreo en temporadas pico.",
                "Gestión de planes de contingencia por saturación de espacio aéreo o condiciones meteorológicas.",
                "Coordinación de operaciones especiales de carga y vuelos de fletamento."
            ]
        }
    ]

def get_functional_requirements() -> List[Dict[str, Any]]:
    """Retorna los 10 requerimientos funcionales del sistema BI."""
    return [
        {
            "id": "RF-01",
            "nombre": "Carga y Procesamiento Eficiente del Dataset",
            "descripcion": "El sistema debe procesar el conjunto de datos de más de 450.000 registros desde el archivo oficial sin bloqueos de memoria ni degradación de rendimiento.",
            "prioridad": "Alta"
        },
        {
            "id": "RF-02",
            "nombre": "Filtrado Multidimensional Reactivo",
            "descripcion": "La interfaz debe permitir aplicar filtros simultáneos por Año, Mes, Empresa, Tráfico (N/I/E), Tipo de Vuelo (R/T/C/A), Ciudad y País O-D, actualizando todos los gráficos en tiempo real.",
            "prioridad": "Alta"
        },
        {
            "id": "RF-03",
            "nombre": "Cálculo Dinámico de Indicadores Estratégicos (KPIs)",
            "descripcion": "El dashboard debe computar de forma dinámica el total de pasajeros, toneladas de carga, operaciones de vuelo, aerolíneas activas y rutas conectadas según los filtros activos.",
            "prioridad": "Alta"
        },
        {
            "id": "RF-04",
            "nombre": "Módulo de Auditoría de Calidad de Datos",
            "descripcion": "El sistema debe incluir una sección visual que evalúe y reporte el cumplimiento de al menos 10 reglas de calidad de datos (duplicados, nulos, tipado, consistencia).",
            "prioridad": "Alta"
        },
        {
            "id": "RF-05",
            "nombre": "Visualización de Series Temporales y Estacionalidad",
            "descripcion": "El sistema debe graficar la evolución mensual e interanual del transporte de pasajeros y carga para el periodo 2020-2026, identificando valles y picos operacionales.",
            "prioridad": "Alta"
        },
        {
            "id": "RF-06",
            "nombre": "Análisis Geográfico de Flujos Origen-Destino",
            "descripcion": "Debe proporcionar rankings interactivos de las principales ciudades y aeropuertos emisores y receptores de pasajeros y carga tanto a nivel nacional como internacional.",
            "prioridad": "Media"
        },
        {
            "id": "RF-07",
            "nombre": "Evaluación de Cuota de Mercado por Operador",
            "descripcion": "El sistema debe calcular y graficar la participación de cada aerolínea en el volumen de pasajeros y carga, permitiendo identificar líderes del mercado y niveles de concentración.",
            "prioridad": "Media"
        },
        {
            "id": "RF-08",
            "nombre": "Explorador Tabular de Datos con Paginación",
            "descripcion": "Debe disponer de una tabla interactiva con búsqueda por texto libre, ordenamiento por columnas y paginación rápida para explorar los registros individuales.",
            "prioridad": "Media"
        },
        {
            "id": "RF-09",
            "nombre": "Informe Técnico Completo Integrado",
            "descripcion": "La aplicación debe integrar el Informe Técnico académico estructurado en Portada, Parte I, II, III, IV y Conclusiones, con datos dinámicos y autoría exclusiva de ANDRES FELIPE TEJEDOR FIGUEROA.",
            "prioridad": "Alta"
        },
        {
            "id": "RF-10",
            "nombre": "Exportación de Reportes y Datos",
            "descripcion": "El usuario debe poder exportar vistas filtradas a formato CSV, imprimir el informe técnico formal y descargar el documento en formatos estándar.",
            "prioridad": "Media"
        }
    ]

def get_eda_questions() -> List[Dict[str, Any]]:
    """Retorna las 8 preguntas de negocio estratégicas con respuestas basadas en datos reales."""
    return [
        {
            "id": "PN-01",
            "pregunta": "¿Cómo ha evolucionado el volumen anual y mensual de pasajeros entre 2020 y 2026?",
            "variables": ["Año", "Número de Mes", "Periodo_Año_Mes", "Pasajeros"],
            "visualizacion": "Gráfico de Líneas con Área y Gradiente Temporal",
            "justificacion": "Las series de tiempo con áreas sombreadas permiten visualizar tendencias estructurales de crecimiento, identificar el punto de inflexión del shock pandémico de 2020 y evaluar la velocidad de recuperación del sector.",
            "resultado_real": "En 2020 se movilizaron solo 2.127.535 pasajeros debido al cierre aeroportuario. En 2021 creció a 3.476.637 (+63.4%), en 2022 a 4.153.111 (+19.5%), en 2023 a 5.174.064 (+24.6%), en 2024 a 5.903.300 (+14.1%) y en 2025 alcanzó el récord histórico de 6.406.320 pasajeros. En los primeros meses de 2026 ya se registran 1.744.195 pasajeros.",
            "hallazgos": "La aviación comercial colombiana experimentó una sólida recuperación en 'V', triplicando el volumen anual de pasajeros entre 2020 y 2025 con una tasa de crecimiento anual compuesta (CAGR) superior al 24.6%.",
            "utilidad_decisiones": "Permite a la Aerocivil proyectar ingresos por tasas aeroportuarias y planificar ampliaciones de capacidad de terminales para absorber el crecimiento sostenido de la demanda."
        },
        {
            "id": "PN-02",
            "pregunta": "¿Cuáles son las principales ciudades y aeropuertos de origen y destino en Colombia?",
            "variables": ["Ciudad Origen", "Ciudad Destino", "Origen", "Destino", "Pasajeros"],
            "visualizacion": "Gráfico de Barras Horizontales Top 10 Comparativo",
            "justificacion": "Las barras horizontales permiten ordenar nítidamente los nodos urbanos por volumen de demanda facilitando la comparación de magnitudes.",
            "resultado_real": "En origen lideran Bogotá D.C. (3.85 M pax / 0.96 M adicionales registrados como BOGOTA), Rionegro/Medellín (2.10 M + 0.55 M), Cartagena de Indias (1.57 M), Santiago de Cali (1.30 M), Barranquilla (0.93 M), Pereira (0.83 M) y Bucaramanga (0.79 M). El patrón en destino es simétrico con Bogotá y Rionegro como los grandes polos receptores.",
            "hallazgos": "Bogotá y Rionegro concentran más del 55% de todo el tráfico de pasajeros de Colombia, evidenciando un modelo fuertemente radial centrado en el aeropuerto El Dorado y José María Córdova.",
            "utilidad_decisiones": "Orienta las políticas de descongestión aérea fomentando vuelos interregionales directos (punto a punto) que no requieran hacer escala forzosa en Bogotá."
        },
        {
            "id": "PN-03",
            "pregunta": "¿Qué aerolíneas concentran la mayor participación del mercado (Market Share)?",
            "variables": ["Nombre", "Sigla Empresa", "Pasajeros", "Carga_Ton"],
            "visualizacion": "Gráfico de Barras con Porcentaje de Participación Acumulada",
            "justificacion": "Facilita la identificación del grado de concentración del mercado y la evaluación del principio de Pareto (80/20).",
            "resultado_real": "Avianca lidera con 6.756.018 pasajeros (23.3% del total), seguida por Copa Airlines con 4.954.826 (17.1%), Satena con 2.092.922 (7.2%), Spirit Airlines con 1.730.690 (6.0%), Easyfly/Clic con 1.666.731 (5.8%), American Airlines con 1.249.685 (4.3%), Air Europa con 756.051 (2.6%), Delta con 742.710 (2.6%) y Aeroméxico con 734.457 (2.5%).",
            "hallazgos": "Existe una alta concentración en los dos primeros operadores (Avianca y Copa suman más del 40% de los pasajeros totales), mientras que operadores regionales como Satena y Easyfly cumplen un rol social crítico en rutas no troncales.",
            "utilidad_decisiones": "Permite a la autoridad aeronáutica regular prácticas tarifarias, velar por la libre competencia y garantizar la conectividad de rutas sociales mediante aerolíneas estatales o incentivadas."
        },
        {
            "id": "PN-04",
            "pregunta": "¿Cómo se distribuye la movilidad entre tráfico Nacional, Internacional y Especial?",
            "variables": ["Tráfico (N/I)", "Pasajeros", "Carga_Ton", "Operaciones"],
            "visualizacion": "Gráfico de Anillo (Donut Chart) con desglose de Pasajeros y Carga",
            "justificacion": "El gráfico de donut muestra de forma inmediata la proporción de cada segmento y el peso relativo del tráfico doméstico frente al transfronterizo.",
            "resultado_real": "En pasajeros, el tráfico Internacional representa 18.801.763 pax (64.9% del volumen global por el gran peso de aerolíneas extranjeras en las bases consolidadas), el Nacional 9.639.698 pax (33.3%) y el Especial 543.702 pax (1.9%). En carga, la distribución es muy equilibrada: Internacional 11.841 Ton (49.8%) y Nacional 11.328 Ton (47.6%).",
            "hallazgos": "La carga aérea muestra una paridad casi perfecta entre el abastecimiento interno del país y el comercio exterior, mientras que los flujos internacionales de pasajeros son altamente sensibles a la conectividad con Norteamérica, Centroamérica y Europa.",
            "utilidad_decisiones": "Optimizar los puestos de control migratorio de Migración Colombia y las zonas aduaneras de la DIAN en aeropuertos con alta vocación internacional."
        },
        {
            "id": "PN-05",
            "pregunta": "¿Cuál es la distribución operacional según el tipo de vuelo (Regular, Charter, Taxi, Adicional)?",
            "variables": ["Tipo Vuelo", "Pasajeros", "Carga_Ton", "Operaciones"],
            "visualizacion": "Gráfico de Barras Apiladas y Donut Operacional",
            "justificacion": "Permite contrastar el volumen de operaciones frente al volumen de pasajeros movilizados por modalidad.",
            "resultado_real": "Los vuelos Regulares (R) dominan ampliamente con 352.312 operaciones (77.3%) y 26.153.560 pasajeros (90.2%). El Taxi Aéreo (T) registra 87.359 operaciones (19.2%) pero solo 1.573.575 pasajeros (5.4%), aunque moviliza 8.953.7 Toneladas de carga (37.6% del total). Los vuelos Charter (C) suman 10.286 vuelos (876.119 pax) y los Adicionales (A) 5.830 vuelos (381.910 pax).",
            "hallazgos": "El Taxi Aéreo es vital para la logística de carga especializada y correo hacia zonas remotas de la Amazonía, Orinoquía y costas, a pesar de tener una capacidad de pasajeros reducida por vuelo.",
            "utilidad_decisiones": "Garantizar infraestructura adecuada para aviación general y taxi aéreo en pistas no controladas y aeródromos secundarios."
        },
        {
            "id": "PN-06",
            "pregunta": "¿Cuáles son las 10 rutas aéreas (pares O-D) más transitadas del país?",
            "variables": ["Ruta_IATA", "Ruta_Ciudad", "Pasajeros", "Carga_Ton"],
            "visualizacion": "Ranking Tabular y de Barras de Conectividad O-D",
            "justificacion": "Permite aislar los corredores aéreos de máxima densidad y evaluar su capacidad de respuesta ante contingencias.",
            "resultado_real": "Las rutas de mayor demanda conectan Bogotá con los grandes polos regionales: BOG → MDE / MDE → BOG (Rionegro/Medellín), BOG → CLO / CLO → BOG (Cali), BOG → CTG / CTG → BOG (Cartagena), BOG → BAQ / BAQ → BOG (Barranquilla) y las rutas internacionales clave hacia Ciudad de Panamá (PTY), Miami (MIA) y Madrid (MAD).",
            "hallazgos": "El 'puente aéreo' Bogotá - Medellín y Bogotá - Cali concentra los mayores factores de ocupación y frecuencia horaria del país.",
            "utilidad_decisiones": "Establecer corredores preferenciales de navegación basada en el desempeño (PBN) para optimizar el consumo de combustible y reducir demoras en el espacio aéreo."
        },
        {
            "id": "PN-07",
            "pregunta": "¿Cómo se relacionan el transporte de pasajeros y el de carga aérea en las distintas operaciones?",
            "variables": ["Pasajeros", "Carga_Correo (Kg)", "Carga_Ton", "Tipo Vuelo"],
            "visualizacion": "Diagrama de Dispersión (Scatter Plot) con Escalas Cruzadas",
            "justificacion": "Permite identificar si los vuelos comerciales combinan eficazmente pasajeros y carga (belly cargo) o si existen operaciones puramente cargueras.",
            "resultado_real": "Se observan dos clústeres claros: un clúster de alta densidad de pasajeros (>150 pax) con carga moderada (0 a 200 kg de equipaje/correo) correspondiente a vuelos regulares comerciales, y un clúster con cero pasajeros pero cargas superiores a 500-1000 kg operado por empresas de carga y taxi aéreo.",
            "hallazgos": "El 37.6% de la carga del país viaja en modalidades no regulares y aeronaves dedicadas, mientras que el resto viaja en las bodegas inferiores de los vuelos comerciales regulares de pasajeros.",
            "utilidad_decisiones": "Coordinar horarios nocturnos para operaciones cargueras en terminales metropolitanas para evitar congestión diurna en pistas."
        },
        {
            "id": "PN-08",
            "pregunta": "¿Qué impacto tuvieron las restricciones de movilidad sanitaria en la estacionalidad del transporte aéreo?",
            "variables": ["Año", "Número de Mes", "Pasajeros"],
            "visualizacion": "Mapa de Calor (Heatmap) / Gráfico Multianual de Meses",
            "justificacion": "Compara mes a mes el comportamiento del tráfico entre el año pandémico (2020) y los años de plena consolidación (2024-2025).",
            "resultado_real": "En 2020 entre abril y agosto el tráfico cayó en más del 95% debido a los cierres preventivos, reactivándose a partir de septiembre de 2020. Para los años 2023, 2024 y 2025 la estacionalidad recuperó su patrón natural con picos marcados en Julio-Agosto (vacaciones de mitad de año) y Diciembre-Enero (temporada de fin de año).",
            "hallazgos": "La resiliencia de la demanda turística y de negocios devolvió la estacionalidad histórica a sus patrones clásicos.",
            "utilidad_decisiones": "Alinear los planes de mantenimiento de pistas y obras aeroportuarias en los meses de menor tráfico (febrero-marzo y septiembre-octubre)."
        }
    ]

def get_storyboard_levels() -> List[Dict[str, Any]]:
    """Retorna la arquitectura en 5 niveles del Storyboard Ejecutivo."""
    return [
        {
            "nivel": "NIVEL 1",
            "titulo": "Resumen Ejecutivo y Macroindicadores",
            "objetivo": "Ofrecer una visión panorámica instantánea de la salud del sistema aeronáutico colombiano.",
            "componentes": [
                "Tarjetas KPI de alto impacto: Total Pasajeros (28.99 M), Carga (23.78 K Ton), Operaciones (455.78 K), Aerolíneas Activas (168) y Rutas Únicas (13.65 K).",
                "Gráfico de resumen de distribución por tipo de tráfico (Nacional vs Internacional) y tipo de vuelo.",
                "Selector global de filtros (Año, Mes, País, Empresa, Tráfico, Modalidad)."
            ],
            "decision_apoyada": "Evaluación del estado general de la industria aérea y cumplimiento de metas del Plan Nacional de Desarrollo."
        },
        {
            "nivel": "NIVEL 2",
            "titulo": "Análisis Temporal y Tendencias Longitudinales",
            "objetivo": "Analizar la evolución cronológica, tasas de crecimiento interanual y patrones de estacionalidad mensual.",
            "componentes": [
                "Evolución anual de pasajeros y vuelos (2020–2026) con tasa de variación porcentual.",
                "Curva mensual continua de demanda (79 periodos YYYY-MM) para detección de picos de vacaciones.",
                "Comparativa de estacionalidad por mes calendario."
            ],
            "decision_apoyada": "Planificación presupuestal, estimación de ingresos por tasas y programación de obras en temporadas bajas."
        },
        {
            "nivel": "NIVEL 3",
            "titulo": "Análisis Geográfico y Red Origen-Destino",
            "objetivo": "Visualizar los flujos espaciales de personas y mercancías a nivel nacional e internacional.",
            "componentes": [
                "Ranking Top 10 de ciudades y aeropuertos de origen y destino más demandados.",
                "Distribución de flujos por países de origen y destino internacional.",
                "Identificación de nodos principales (Hubs) vs aeropuertos alimentadores (Spokes)."
            ],
            "decision_apoyada": "Inversión en infraestructura aeroportuaria, modernización de pistas y diseño de incentivos a la descentralización aérea."
        },
        {
            "nivel": "NIVEL 4",
            "titulo": "Análisis de Oferta de Mercado y Operadores",
            "objetivo": "Monitorear la competencia, concentración de mercado y desempeño por aerolínea.",
            "componentes": [
                "Market Share de pasajeros y carga por aerolínea (Top 10 y cola larga).",
                "Desglose por modalidad operativa (Regular, Taxi Aéreo, Charter, Vuelos Adicionales).",
                "Relación entre volumen de operaciones de vuelo y pasajeros transportados por aerolínea."
            ],
            "decision_apoyada": "Regulación antimonopolio, asignación equitativa de slots y fomento a nuevas aerolíneas regionales."
        },
        {
            "nivel": "NIVEL 5",
            "titulo": "Detalle Operacional y Matriz de Rutas",
            "objetivo": "Permitir la inspección granular a nivel de par origen-destino y registro de vuelo individual.",
            "componentes": [
                "Matriz de conectividad de los principales corredores aéreos (Top 15 rutas).",
                "Diagrama de dispersión Pasajeros vs Carga por tipo de aeronave/vuelo.",
                "Explorador tabular con búsqueda libre, filtros dinámicos, ordenamiento y exportación a CSV."
            ],
            "decision_apoyada": "Optimización de rutas específicas por parte de controladores aéreos y fiscalización de reportes operativos de aerolíneas."
        }
    ]
