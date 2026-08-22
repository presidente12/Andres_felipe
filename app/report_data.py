"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
MÓDULO DE GENERACIÓN DEL INFORME TÉCNICO OFICIAL PERSONALIZADO
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
Docente:    MG. ANDREW ARNEDO PERTUZ
Institución: Corporación Universitaria Rafael Núñez
Año:        2026
================================================================================
"""

from typing import Dict, Any
from app.analytics import (
    get_data_dictionary,
    get_derived_variables,
    get_kpi_definitions,
    get_user_profiles,
    get_functional_requirements,
    get_eda_questions,
    get_storyboard_levels
)

def get_full_report_content(dataset_stats: Dict[str, Any] = None, quality_audit: list = None) -> Dict[str, Any]:
    """Retorna la estructura jerárquica y textual completa del Informe Técnico Oficial Exclusivo."""
    
    total_pax_str = "28,985,163"
    total_carga_str = "23,784.47 Ton (23,784,479.91 Kg)"
    total_reg_str = "455,787"
    total_aerolineas = "168"
    total_rutas = "13,652"

    if dataset_stats:
        total_pax_str = f"{dataset_stats.get('total_pasajeros', 28985163):,}"
        total_carga_str = f"{dataset_stats.get('total_carga_ton', 23784.47):,.2f} Ton ({dataset_stats.get('total_carga_kg', 23784479.91):,.2f} Kg)"
        total_reg_str = f"{dataset_stats.get('total_registros', 455787):,}"
        total_aerolineas = f"{dataset_stats.get('empresas_nombres', 168)}"
        total_rutas = f"{dataset_stats.get('rutas_iata_unicas', 13652):,}"

    return {
        "portada": {
            "institucion": "CORPORACIÓN UNIVERSITARIA RAFAEL NÚÑEZ",
            "facultad_programa": "FACULTAD DE INGENIERÍA • ESPECIALIZACIÓN EN ANALÍTICA DE DATOS",
            "caso_estudio": "CASO DE ESTUDIO – UNIDAD ADMINISTRATIVA ESPECIAL DE AERONÁUTICA CIVIL (UAEAC)",
            "titulo": "INFORME TÉCNICO Y ARQUITECTURA DE VISUALIZACIÓN ANALÍTICA",
            "subtitulo": "Diseño Metodológico de Inteligencia de Negocios y Dashboard Ejecutivo para la Monitorización del Tráfico Aéreo Origen-Destino (2020–2026)",
            "estudiante": "ANDRES FELIPE TEJEDOR FIGUEROA",
            "docente": "MG. ANDREW ARNEDO PERTUZ",
            "ciudad_fecha": "Cartagena de Indias, D. T. y C. – Año 2026"
        },
        "resumen_ejecutivo": {
            "titulo": "RESUMEN EJECUTIVO DEL PROYECTO",
            "contenido": (
                "El presente informe técnico plasma el desarrollo integral de la primera fase de consultoría analítica y "
                "Business Intelligence (BI) encomendada por la Unidad Administrativa Especial de Aeronáutica Civil de Colombia (Aerocivil). "
                "El estudio aborda el análisis del transporte aéreo comercial origen-destino en Colombia para el septenio comprendido entre 2020 y 2026, "
                f"utilizando como insumo primario el repositorio oficial consolidado de {total_reg_str} registros de vuelo, que amparan la movilización de "
                f"{total_pax_str} pasajeros comerciales y {total_carga_str} de carga y correo en una malla de {total_rutas} rutas interconectadas.\n\n"
                "Siguiendo con rigurosidad las cuatro etapas metodológicas de un proyecto de visualización analítica (Definición del Problema, "
                "Comprensión del Negocio, Ingeniería de Datos / ETL y Análisis Exploratorio de Datos), se diseñó e implementó un sistema web interactivo "
                "de alto rendimiento que transforma la data transaccional en decisiones de política pública, optimización de infraestructura y conectividad territorial."
            )
        },
        "parte_1": {
            "titulo": "PARTE I. DEFINICIÓN DEL PROBLEMA",
            "secciones": [
                {
                    "num": "1.1",
                    "titulo": "Contextualización del Problema Aeronáutico",
                    "contenido": (
                        "La República de Colombia posee una geografía singular caracterizada por tres ramales cordilleranos y vastas regiones selváticas "
                        "y llaneras, lo que convierte al transporte aéreo en un servicio público esencial y en un eje irremplazable de integración nacional y "
                        "competitividad internacional. La Aeronáutica Civil de Colombia (UAEAC), en su condición de autoridad regulatoria y operadora de la "
                        "infraestructura de navegación, enfrenta el desafío de gestionar un sector dinámico que experimentó una contracción histórica en 2020 "
                        f"y una posterior expansión acelerada hasta superar los 6.4 millones de pasajeros anuales en 2025.\n\n"
                        f"En el periodo 2020–2026, la base de datos de 'Tráfico Origen-Destino' consolidó exactamente {total_reg_str} registros operacionales, "
                        f"amparando {total_pax_str} pasajeros comerciales y {total_carga_str} de carga a través de {total_rutas} rutas nacionales e internacionales.\n\n"
                        "La implementación de un Dashboard Ejecutivo permite centralizar esta información masiva, transformando registros transaccionales en "
                        "indicadores de control visual en tiempo real para optimizar la planificación de pistas, terminales y espacio aéreo."
                    )
                },
                {
                    "num": "1.2",
                    "titulo": "Diagnóstico de la Situación y Soporte a la Decisión",
                    "contenido": (
                        "A partir de la exploración analítica de los datos, se identificaron tres ámbitos decisionales críticos donde el Dashboard Ejecutivo genera valor transformador:\n\n"
                        "1. Decisiones Estratégico-Regulatorias: Vigilancia de la concentración de mercado (Avianca y Copa Airlines dominan el 40.4% del tráfico), "
                        "aprobación de nuevas rutas internacionales y calibración de subsidios de fomento estatal para rutas sociales en regiones no interconectadas.\n\n"
                        "2. Decisiones de Infraestructura y Capacidad (CAPEX): Priorización de inversiones en nodos saturados como Bogotá (El Dorado) y Rionegro (José María Córdova), "
                        "que concentran más del 55% del pasaje, así como modernización de bodegas de carga fría para exportaciones perecederas.\n\n"
                        "3. Decisiones de Gestión Táctica del Espacio Aéreo (ATC): Estimación de la estacionalidad por temporadas pico para la asignación eficiente de slots, "
                        "mitigación de congestión en pistas y dotación óptima de controladores de tránsito aéreo."
                    )
                },
                {
                    "num": "1.3",
                    "titulo": "Formulación del Problema",
                    "contenido": (
                        "¿De qué manera un sistema integral de Business Intelligence y Visualización de Datos, sustentado en un pipeline ETL automatizado "
                        "y un modelo analítico multidimensional sobre los 455.787 registros oficiales de la Aeronáutica Civil (2020–2026), puede dotar a la "
                        "alta gerencia de tableros de control ejecutivos y KPIs dinámicos que optimicen la planificación estratégica, la gobernanza de la red "
                        "aeroportuaria y la toma de decisiones informadas en el transporte aéreo de Colombia?"
                    )
                },
                {
                    "num": "1.4",
                    "titulo": "Objetivo General",
                    "contenido": (
                        "Diseñar e implementar una solución web profesional de Visualización de Datos y Business Intelligence que integre un proceso "
                        "ETL riguroso con 10 reglas de calidad, un modelo dimensional en SQLite/Parquet y un Dashboard Ejecutivo interactivo para monitorear "
                        "el transporte aéreo comercial en Colombia durante el periodo 2020–2026."
                    )
                },
                {
                    "num": "1.5",
                    "titulo": "Cinco Objetivos Específicos",
                    "items": [
                        "1. Estructurar el proceso de Extracción, Transformación y Carga (ETL) sobre los 455.787 registros, asegurando la auditoría de 10 reglas de calidad y la creación de 6 variables derivadas.",
                        "2. Analizar el diccionario oficial de 16 variables, estableciendo la clasificación dimensional (dimensiones temporales, espaciales, operacionales y medidas cuantitativas) y especificando los perfiles de usuario.",
                        "3. Formular y calcular de manera reactiva un conjunto de 6 Indicadores Clave de Desempeño (KPIs) estratégicos de movilidad, carga, operaciones, concentración y conectividad.",
                        "4. Conducir un Análisis Exploratorio de Datos (EDA) respondiendo mediante visualizaciones cuantitativas a 8 preguntas de negocio estratégicas con hallazgos empíricos y utilidad decisional.",
                        "5. Proponer un Storyboard Ejecutivo estructurado en 5 niveles jerárquicos y desplegar la aplicación web funcional junto con el presente informe técnico embebido."
                    ]
                },
                {
                    "num": "1.6",
                    "titulo": "Indicadores Estratégicos (KPIs del Dashboard)",
                    "kpis": get_kpi_definitions()
                }
            ]
        },
        "parte_2": {
            "titulo": "PARTE II. COMPRENSIÓN DEL NEGOCIO",
            "secciones": [
                {
                    "num": "2.1",
                    "titulo": "Análisis Exhaustivo del Diccionario de Datos Oficial",
                    "descripcion": "Tabla analítica oficial de las 16 variables suministradas por la Aeronáutica Civil:",
                    "tabla_diccionario": get_data_dictionary()
                },
                {
                    "num": "2.2",
                    "titulo": "Clasificación Dimensional de Variables",
                    "contenido": (
                        "• Dimensiones Temporales (Año, Mes, Periodo_Año_Mes, Mes_Nombre): Para series longitudinales, variaciones interanuales y estacionalidad.\n\n"
                        "• Dimensiones Geográficas (Origen, Destino, Nombres de Aeropuertos, Ciudades, Países, Rutas): Mapeo topológico de flujos y densidad O-D.\n\n"
                        "• Dimensiones Operacionales (Sigla Empresa, Nombre, Tráfico N/I, Tipo Vuelo, Categoria_Movilidad): Estructura del modelo de servicio comercial.\n\n"
                        "• Medidas Cuantitativas Aditivas (Pasajeros, Carga_Correo Kg, Carga_Ton, Conteo de Vuelos): Métricas primarias aditivas."
                    )
                },
                {
                    "num": "2.3",
                    "titulo": "Perfiles de Usuario y Toma de Decisiones",
                    "usuarios": get_user_profiles()
                },
                {
                    "num": "2.4",
                    "titulo": "Requerimientos Funcionales del Sistema (RF)",
                    "requerimientos": get_functional_requirements()
                }
            ]
        },
        "parte_3": {
            "titulo": "PARTE III. PREPARACIÓN DE LOS DATOS (ETL)",
            "secciones": [
                {
                    "num": "3.1",
                    "titulo": "Descripción del Flujo de Ingeniería de Datos (ETL)",
                    "contenido": (
                        "• Extracción: Lectura y tipado optimizado del archivo Excel de 26.7 MB con 455.787 registros y 16 columnas.\n\n"
                        "• Transformación: Ejecución de 10 reglas de calidad de datos, coerción de campos mixtos, imputación transparente de nulos y cálculo de 6 variables derivadas.\n\n"
                        "• Carga: Almacenamiento dual en Parquet columnar y base SQLite indexada con 10 índices B-Tree para respuesta en < 50ms."
                    )
                },
                {
                    "num": "3.2",
                    "titulo": "Matriz de Auditoría de Calidad de Datos (10 Reglas RC)",
                    "calidad": quality_audit or []
                },
                {
                    "num": "3.3",
                    "titulo": "Transformaciones Aplicadas y Tratamientos",
                    "items": [
                        "Coerción de tipo de Pasajeros a entero int64 con imputación fundamentada de 52 valores nulos con 0.",
                        "Coerción de tipos mixtos en Carga_Correo (Kg) a float64 e imputación de nulos con 0.0.",
                        "Corrección de escala decimal en Año (2.02..2.026) a enteros en rango calendario oficial [2020, 2026].",
                        "Estandarización de códigos IATA y nombres geográficos mediante funciones de trim y uppercase."
                    ]
                },
                {
                    "num": "3.4",
                    "titulo": "Seis Variables Derivadas Estratégicas Creadas",
                    "variables_derivadas": get_derived_variables()
                }
            ]
        },
        "parte_4": {
            "titulo": "PARTE IV. ANÁLISIS EXPLORATORIO DE DATOS (EDA)",
            "secciones": [
                {
                    "num": "4.1",
                    "titulo": "Respuestas Cuantitativas a las 8 Preguntas de Negocio",
                    "preguntas": get_eda_questions()
                },
                {
                    "num": "4.2",
                    "titulo": "Storyboard del Dashboard Ejecutivo (5 Niveles)",
                    "storyboard": get_storyboard_levels()
                }
            ]
        },
        "conclusiones": {
            "titulo": "CONCLUSIONES Y RECOMENDACIONES ESTRATÉGICAS",
            "items": [
                "1. Solidez y Resiliencia en la Recuperación Aérea: La movilidad aérea en Colombia experimentó un rebote contundente pospandemia, pasando de 2.127.535 pasajeros en 2020 a 6.406.320 en 2025 (+201%), ratificando la elasticidad del sector como motor económico.",
                "2. Urgencia de Descentralización Aeroportuaria: La concentración de más del 55% del tráfico de pasajeros en Bogotá (El Dorado) y Rionegro (José María Córdova) exige estructurar incentivos para fomentar rutas interregionales directas punto a punto sin escala forzosa en la capital.",
                "3. Rol Crítico del Taxi Aéreo en Logística: A pesar de movilizar el 5.43% de los pasajeros, el Taxi Aéreo canaliza el 37.65% de todo el tonelaje de carga del país (8.953,7 Ton), constituyendo la columna vertebral de abastecimiento para la Orinoquía, Amazonía y litoral pacífico.",
                "4. Institucionalización de la Gobernanza del Dato: La presencia de 52 nulos en pasajeros, 70 duplicados y anomalías de escala en años justifica la adopción permanente del pipeline ETL automatizado para certificar la calidad de los boletines estadísticos oficiales de la Aerocivil.",
                "5. Valor Transformador del Dashboard Ejecutivo: La solución web desarrollada dota a la entidad de una plataforma analítica interactiva, transparente y fundamentada en datos reales para liderar la transformación digital del sector aeronáutico colombiano."
            ]
        }
    }
