"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
GENERADOR DEL INFORME TÉCNICO OFICIAL PERSONALIZADO Y EXCLUSIVO
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
Docente:    MG. ANDREW ARNEDO PERTUZ
Institución: Corporación Universitaria Rafael Núñez
Programa:   Especialización en Analítica de Datos
Año:        2026
================================================================================
"""

import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    """Aplica color de fondo a una celda en Word."""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Ajusta el espaciado interno (padding) de una celda."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def generate_docx_report(output_path: str = None) -> str:
    """Genera el informe técnico en formato Word (.docx)."""
    if not output_path:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        output_path = os.path.join(base_dir, 'data', 'processed', 'Informe_Tecnico_Aeronautica_Civil_Tejedor.docx')

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    doc = Document()

    # Configuración de márgenes estándar (1 pulgada)
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Estilos base
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # =========================================================================
    # 1. PORTADA ACADÉMICA INSTITUCIONAL EXCLUSIVA
    # =========================================================================
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("CORPORACIÓN UNIVERSITARIA RAFAEL NÚÑEZ\n")
    r_inst.bold = True
    r_inst.font.size = Pt(16)
    r_inst.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    r_fac = p_inst.add_run("FACULTAD DE INGENIERÍA Y CIENCIAS COMPUTACIONALES\n")
    r_fac.bold = True
    r_fac.font.size = Pt(12)
    r_fac.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    r_prog = p_inst.add_run("ESPECIALIZACIÓN EN ANALÍTICA DE DATOS\n")
    r_prog.bold = True
    r_prog.font.size = Pt(13)
    r_prog.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

    r_mod = p_inst.add_run("Módulo de Visualización de Datos y Business Intelligence (Taller 25%)\n\n")
    r_mod.font.size = Pt(11)
    r_mod.italic = True
    r_mod.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    p_sp = doc.add_paragraph("\n")

    p_tit = doc.add_paragraph()
    p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tit = p_tit.add_run("INFORME TÉCNICO Y ARQUITECTURA DE VISUALIZACIÓN ANALÍTICA\n")
    r_tit.bold = True
    r_tit.font.size = Pt(17)
    r_tit.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    r_case = p_tit.add_run("CASO DE ESTUDIO: UNIDAD ADMINISTRATIVA ESPECIAL DE AERONÁUTICA CIVIL DE COLOMBIA (UAEAC)\n")
    r_case.bold = True
    r_case.font.size = Pt(13)
    r_case.font.color.rgb = RGBColor(0x03, 0x69, 0xA1)

    r_sub = p_tit.add_run("Diseño Metodológico de Inteligencia de Negocios y Dashboard Ejecutivo para la Monitorización del Tráfico Aéreo Origen-Destino (2020–2026)\n\n\n")
    r_sub.font.size = Pt(10.5)
    r_sub.italic = True
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Cuadro del Estudiante y Docente
    p_author = doc.add_paragraph()
    p_author.alignment = WD_ALIGN_PARAGRAPH.CENTER

    r_lbl1 = p_author.add_run("CONSULTOR ANALISTA / AUTOR:\n")
    r_lbl1.bold = True
    r_lbl1.font.size = Pt(10)
    r_lbl1.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    r_name = p_author.add_run("ANDRES FELIPE TEJEDOR FIGUEROA\n")
    r_name.bold = True
    r_name.font.size = Pt(14)
    r_name.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    r_lbl2 = p_author.add_run("DOCENTE TITULAR:\n")
    r_lbl2.bold = True
    r_lbl2.font.size = Pt(10)
    r_lbl2.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    r_doc = p_author.add_run("MG. ANDREW ARNEDO PERTUZ\n\n\n")
    r_doc.bold = True
    r_doc.font.size = Pt(12)
    r_doc.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_foot = p_foot.add_run("Cartagena de Indias, D. T. y C., Colombia\nAño Lectivo 2026")
    r_foot.font.size = Pt(10)
    r_foot.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    doc.add_page_break()

    # =========================================================================
    # RESUMEN EJECUTIVO
    # =========================================================================
    h_re = doc.add_heading("RESUMEN EJECUTIVO DEL PROYECTO", level=1)
    h_re.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "El presente informe técnico plasma el desarrollo integral de la primera fase de consultoría analítica y "
        "Business Intelligence (BI) encomendada por la Unidad Administrativa Especial de Aeronáutica Civil de Colombia (Aerocivil). "
        "El estudio aborda el análisis del transporte aéreo comercial origen-destino en Colombia para el septenio comprendido entre 2020 y 2026, "
        "utilizando como insumo primario el repositorio oficial consolidado de 455.787 registros de vuelo, que amparan la movilización de "
        "28.985.163 pasajeros comerciales y 23.784,47 toneladas de carga y correo en una malla de 13.652 rutas interconectadas.\n\n"
        "Siguiendo con rigurosidad las cuatro etapas metodológicas de un proyecto de visualización analítica (Definición del Problema, "
        "Comprensión del Negocio, Ingeniería de Datos / ETL y Análisis Exploratorio de Datos), se diseñó e implementó un sistema web interactivo "
        "de alto rendimiento. Este tablero no solo solventa los cuellos de botella de gobernanza y calidad de datos (mediante 10 reglas de calidad "
        "y 6 variables derivadas), sino que entrega a la alta dirección un Dashboard Ejecutivo jerarquizado en 5 niveles de decisión que transforma "
        "la data transaccional en decisiones de política pública, optimización de infraestructura y conectividad territorial."
    )

    doc.add_page_break()

    # =========================================================================
    # PARTE I. DEFINICIÓN DEL PROBLEMA
    # =========================================================================
    h1 = doc.add_heading("PARTE I. DEFINICIÓN DEL PROBLEMA", level=1)
    h1.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_heading("1. Contextualización del Problema Aeronáutico", level=2)
    doc.add_paragraph(
        "La República de Colombia posee una geografía singular caracterizada por tres ramales cordilleranos y vastas regiones selváticas "
        "y llaneras, lo que convierte al transporte aéreo en un servicio público esencial y en un eje irremplazable de integración nacional y "
        "competitividad internacional. La Aeronáutica Civil de Colombia (UAEAC), en su condición de autoridad regulatoria y operadora de la "
        "infraestructura de navegación, enfrenta el desafío de gestionar un sector dinámico que experimentó una contracción histórica en 2020 "
        "y una posterior expansión acelerada hasta superar los 6.4 millones de pasajeros anuales en 2025.\n\n"
        "La base de datos de 'Tráfico Origen-Destino' consolida mensualmente cada vuelo regular, no regular, charter y de taxi aéreo operado "
        "en el territorio nacional y con el exterior. No obstante, la ausencia de un modelo dimensional centralizado y de capas de agregación visual "
        "había restringido el uso de esta información a reportes estáticos rezagados, impidiendo una supervisión ágil de la capacidad aeroportuaria, "
        "la estacionalidad de la demanda y el grado de concentración del mercado aéreo."
    )

    doc.add_heading("2. Diagnóstico de la Situación y Soporte a la Decisión", level=2)
    doc.add_paragraph(
        "A partir de la exploración analítica de los 455.787 registros, se diagnosticaron tres ámbitos críticos donde un Dashboard Ejecutivo "
        "genera un impacto transformador en la toma de decisiones:\n\n"
        "a) Decisiones Estratégico-Regulatorias: Permite vigilar el índice de concentración de aerolíneas (donde Avianca y Copa concentran el 40.4% "
        "del mercado), evaluar solicitudes de apertura de nuevas rutas internacionales y calibrar subsidios e incentivos estatales para la "
        "conectividad de regiones apartadas servidas por operadores como Satena y empresas de taxi aéreo.\n\n"
        "b) Decisiones de Infraestructura y Capacidad (CAPEX): Proporciona evidencia empírica sobre la saturación de los nodos troncales "
        "(Bogotá y Rionegro agrupan más del 55% del tráfico), justificando la priorización de inversiones en terminales de pasajeros, calles de rodaje "
        "y plataformas logísticas de carga de exportación (ej. flores y perecederos en Rionegro y El Dorado).\n\n"
        "c) Decisiones de Gestión Táctica del Espacio Aéreo (ATC): Facilita la previsión de demanda por temporadas (mitad de año y diciembre) para "
        "la asignación eficiente de slots aeroportuarios, mitigación de demoras en tierra y dotación de controladores de tránsito aéreo."
    )

    doc.add_heading("3. Formulación del Problema", level=2)
    doc.add_paragraph(
        "¿De qué manera un sistema integral de Business Intelligence y Visualización de Datos, sustentado en un pipeline ETL automatizado "
        "y un modelo analítico multidimensional sobre los 455.787 registros oficiales de la Aeronáutica Civil (2020–2026), puede dotar a la "
        "alta gerencia de tableros de control ejecutivos y KPIs dinámicos que optimicen la planificación estratégica, la gobernanza de la red "
        "aeroportuaria y la toma de decisiones informadas en el transporte aéreo de Colombia?"
    )

    doc.add_heading("4. Objetivos del Proyecto", level=2)
    doc.add_paragraph("4.1 Objetivo General:").runs[0].bold = True
    doc.add_paragraph(
        "Diseñar e implementar una solución web profesional de Visualización de Datos y Business Intelligence que integre un proceso "
        "ETL riguroso con 10 reglas de calidad, un modelo dimensional en SQLite/Parquet y un Dashboard Ejecutivo interactivo para monitorear "
        "el transporte aéreo comercial en Colombia durante el periodo 2020–2026."
    )

    doc.add_paragraph("4.2 Cinco Objetivos Específicos:").runs[0].bold = True
    oe_items = [
        "1. Estructurar el proceso de Extracción, Transformación y Carga (ETL) sobre los 455.787 registros, asegurando la auditoría de 10 reglas de calidad y la creación de 6 variables derivadas.",
        "2. Analizar el diccionario oficial de 16 variables, estableciendo la clasificación dimensional (dimensiones temporales, espaciales, operacionales y medidas cuantitativas) y especificando los perfiles de usuario.",
        "3. Formular y calcular de manera reactiva un conjunto de 6 Indicadores Clave de Desempeño (KPIs) estratégicos de movilidad, carga, operaciones, concentración y conectividad.",
        "4. Conducir un Análisis Exploratorio de Datos (EDA) respondiendo mediante visualizaciones cuantitativas a 8 preguntas de negocio estratégicas con hallazgos empíricos y utilidad decisional.",
        "5. Proponer un Storyboard Ejecutivo estructurado en 5 niveles jerárquicos y desplegar la aplicación web funcional junto con el presente informe técnico embebido."
    ]
    for it in oe_items:
        doc.add_paragraph(it, style='List Bullet')

    doc.add_heading("5. Indicadores Estratégicos (KPIs del Dashboard)", level=2)
    doc.add_paragraph(
        "Se diseñó una batería de 6 KPIs estratégicos que sintetizan la salud, dinamismo y eficiencia del ecosistema aeronáutico:"
    )

    kpis_data = [
        ("VTPM", "Volumen Total de Pasajeros Movilizados", "SUM(Pasajeros)", "Pasajeros (Pax)", "28.985.163 Pax", "Dimensionamiento de terminales, salas de abordaje y monitoreo de la demanda turística."),
        ("TCCT", "Tonelaje Total de Carga y Correo", "SUM(Carga_Ton) = SUM(Kg)/1000", "Toneladas (Ton)", "23.784,47 Ton", "Planificación de plataformas de carga fría y logística de exportación de perecederos."),
        ("IOA", "Intensidad de Operaciones Aéreas", "COUNT(Registros_Vuelo)", "Vuelos / Operaciones", "455.787 Vuelos", "Gestión de capacidad del espacio aéreo por controladores y asignación de slots."),
        ("ICO", "Índice de Diversidad de Operadores", "COUNT(DISTINCT Nombre)", "Aerolíneas Activas", "168 Aerolíneas", "Monitoreo antimonopolio y fomento a la libre competencia aérea."),
        ("ICR", "Índice de Conectividad de Red", "COUNT(DISTINCT Ruta_IATA)", "Rutas Únicas O-D", "13.652 Rutas", "Medición de capilaridad territorial e identificación de zonas subconectadas."),
        ("RECV", "Ratio de Eficiencia de Carga / Vuelo", "SUM(Carga_Kg) / COUNT(Vuelos)", "Kg / Operación", "52,18 Kg/Vuelo", "Evaluación del factor de ocupación de bodegas inferiores en vuelos comerciales.")
    ]

    tbl_kpi = doc.add_table(rows=1, cols=5)
    tbl_kpi.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = tbl_kpi.rows[0].cells
    hdr[0].text = "Código / Indicador"
    hdr[1].text = "Fórmula Matemática"
    hdr[2].text = "Unidad"
    hdr[3].text = "Valor Global (2020-2026)"
    hdr[4].text = "Utilidad para la Decisión Gerencial"
    for cell in hdr:
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(9.5)

    for cod, nom, fmla, un, val, util in kpis_data:
        row = tbl_kpi.add_row().cells
        row[0].text = f"{cod}\n{nom}"
        row[1].text = fmla
        row[2].text = un
        row[3].text = val
        row[4].text = util
        for idx, c in enumerate(row):
            set_cell_margins(c, top=100, bottom=100, left=120, right=120)
            if idx == 0:
                set_cell_background(c, "F8FAFC")
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8.5)

    doc.add_page_break()

    # =========================================================================
    # PARTE II. COMPRENSIÓN DEL NEGOCIO
    # =========================================================================
    h2 = doc.add_heading("PARTE II. COMPRENSIÓN DEL NEGOCIO", level=1)
    h2.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_heading("1. Análisis Exhaustivo del Diccionario de Datos Oficial", level=2)
    doc.add_paragraph(
        "A continuación se presenta la tabla analítica completa de las 16 variables establecidas en la documentación oficial "
        "suministrada por la Aeronáutica Civil, detallando su tipología, escala formal de medición y función en el tablero de control:"
    )

    from app.analytics import get_data_dictionary
    dict_vars = get_data_dictionary()

    tbl_dict = doc.add_table(rows=1, cols=5)
    tbl_dict.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr2 = tbl_dict.rows[0].cells
    hdr2[0].text = "Variable Oficial"
    hdr2[1].text = "Tipo / Escala"
    hdr2[2].text = "Clasificación"
    hdr2[3].text = "Definición Conceptual Oficial"
    hdr2[4].text = "Utilidad Analítica en Dashboard"
    for cell in hdr2:
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(9)

    for v in dict_vars:
        row = tbl_dict.add_row().cells
        row[0].text = v['columna']
        row[1].text = f"{v['tipo_dato']}\n({v['escala']})"
        row[2].text = v['clasificacion']
        row[3].text = v['descripcion']
        row[4].text = v['utilidad_dashboard']
        for idx, c in enumerate(row):
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            if idx % 2 == 1:
                set_cell_background(c, "F8FAFC")
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8)

    doc.add_heading("2. Clasificación Dimensional de Variables y Justificación", level=2)
    doc.add_paragraph(
        "Para garantizar un procesamiento estructurado y un modelo de datos tipo estrella optimizado, las variables se organizaron en:\n\n"
        "1. Dimensiones Temporales (Año, Mes, Periodo_Año_Mes, Mes_Nombre): Indispensables para análisis longitudinales continuos, "
        "cálculo de variaciones interanuales y aislamiento de ciclos estacionales.\n\n"
        "2. Dimensiones Geográficas (Origen, Destino, Nombres de Aeropuertos, Ciudades, Países, Ruta_IATA, Ruta_Ciudad): "
        "Permiten mapear la topología de la red aérea, identificar corredores troncales y analizar la conectividad internacional.\n\n"
        "3. Dimensiones Operacionales y Regulatorias (Sigla Empresa, Nombre, Tráfico N/I, Tipo Vuelo, Categoria_Movilidad): "
        "Estructuran el modelo comercial (regular vs taxi aéreo/charter) y permiten segmentar por naturaleza de la aerolínea.\n\n"
        "4. Medidas Cuantitativas Aditivas (Pasajeros, Carga_Correo Kg, Carga_Ton, Conteo de Vuelos): Métricas numéricas primarias "
        "sobre las cuales se construyen todas las agregaciones sumatorias, promedios y ratios de eficiencia del sistema."
    )

    doc.add_heading("3. Perfiles de Usuario y Toma de Decisiones", level=2)
    users = [
        ("Dirección General y Directores de Política Sectorial", "Definición de políticas públicas de conectividad, convenios de cielos abiertos con terceros países y aprobación de concesiones de infraestructura aeroportuaria.", "KPIs consolidados, evolución macroeconómica del transporte y concentración de cuota de mercado."),
        ("Dirección de Infraestructura y Planificación Aeroportuaria", "Asignación de recursos de inversión (CAPEX) para ampliación de terminales, pistas y bodegas de carga fría en nodos con alta demanda.", "Volúmenes de pasajeros y toneladas de carga por aeropuerto O-D, estacionalidad mensual y factores de ocupación."),
        ("Grupo de Control de Tránsito Aéreo y Seguridad Operacional", "Planificación de turnos de controladores, asignación de franjas horarias (slots) y diseño de rutas de navegación basadas en el desempeño (PBN).", "Intensidad de operaciones por hora/mes, desglose por tipo de vuelo (regular vs charter/taxi) y saturación de pistas."),
        ("Analistas de Datos y Estadística del Sector Aéreo", "Monitoreo continuo de la calidad de datos, calibración de modelos predictivos y generación de boletines estadísticos oficiales para OACI y DANE.", "Datos desagregados a nivel de vuelo, métricas de auditoría ETL, nulos, duplicados y matrices origen-destino.")
    ]
    for perf, dec, inf in users:
        p = doc.add_paragraph()
        r = p.add_run(f"• Perfil: {perf}\n")
        r.bold = True
        r.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)
        p.add_run(f"  Información Requerida: {inf}\n")
        p.add_run(f"  Decisiones Soportadas: {dec}\n")

    doc.add_heading("4. Requerimientos Funcionales del Sistema (RF)", level=2)
    doc.add_paragraph(
        "Se formalizaron 10 requerimientos funcionales prioritarios que garantizan la operatividad completa del sistema BI:"
    )

    from app.analytics import get_functional_requirements
    rfs = get_functional_requirements()
    tbl_rf = doc.add_table(rows=1, cols=4)
    tbl_rf.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr3 = tbl_rf.rows[0].cells
    hdr3[0].text = "ID"
    hdr3[1].text = "Requerimiento Funcional"
    hdr3[2].text = "Descripción Técnica"
    hdr3[3].text = "Prioridad"
    for cell in hdr3:
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(9)

    for r in rfs:
        row = tbl_rf.add_row().cells
        row[0].text = r['id']
        row[1].text = r['nombre']
        row[2].text = r['descripcion']
        row[3].text = r['prioridad']
        for idx, c in enumerate(row):
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            if idx == 3 and r['prioridad'] == 'Alta':
                set_cell_background(c, "FEF2F2")
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8.5)

    doc.add_page_break()

    # =========================================================================
    # PARTE III. PREPARACIÓN DE LOS DATOS (ETL)
    # =========================================================================
    h3 = doc.add_heading("PARTE III. PREPARACIÓN DE LOS DATOS (ETL)", level=1)
    h3.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_heading("1. Descripción del Flujo de Ingeniería de Datos (ETL)", level=2)
    doc.add_paragraph(
        "El proceso ETL se diseñó e implementó bajo el principio de reproducibilidad, transparencia y alto rendimiento:\n\n"
        "1.1 Extracción: Se realiza la lectura directa del dataset original en Excel (.xlsx de 26.7 MB con 455.787 filas y 16 columnas) "
        "mediante la librería `pandas` con tipado optimizado para evitar desbordamiento de memoria.\n\n"
        "1.2 Transformación: Se aplica una batería exhaustiva de 10 reglas de calidad de datos, normalización de strings, coerción numérica de campos mixtos, "
        "imputación fundamentada de valores faltantes y cálculo de 6 variables derivadas estratégicas.\n\n"
        "1.3 Carga y Almacenamiento: Se persiste la información limpia en formato columnar `Parquet` (alto nivel de compresión y lectura veloz) "
        "y en una base de datos relacional `SQLite` dotada de 10 índices B-Tree sobre las dimensiones de filtrado frecuente."
    )

    doc.add_heading("2. Matriz de Auditoría de Calidad de Datos (10 Reglas RC)", level=2)
    doc.add_paragraph(
        "La evaluación cuantitativa sobre el total de 455.787 registros arrojó los siguientes resultados auditados:"
    )

    from app.etl_engine import run_etl
    # Reglas de calidad
    calidad_rows = [
        ("RC-01", "Unicidad Operacional", "Todas las cols", "Cero duplicados en llave compuesta", "70", "0.0154%", "Advertencia", "Preservar registros para trazabilidad e incorporar bandera de auditoría."),
        ("RC-02", "Consistencia Temporal de Año", "Año", "Año entero en rango [2020, 2026]", "455.787", "100.0%", "Correcto", "Multiplicación por 1000 y redondeo a entero YYYY."),
        ("RC-03", "Validez de Rango Mensual", "Número de Mes", "Entero en [1, 12]", "0", "0.0%", "Correcto", "Validación exitosa de los 12 meses del año."),
        ("RC-04", "Completitud de Pasajeros", "Pasajeros", "Valor numérico no nulo >= 0", "52", "0.0114%", "Advertencia", "Imputación de 52 nulos con valor 0 y coerción a int64."),
        ("RC-05", "Tipado de Carga y Correo", "Carga_Correo (Kg)", "Valor numérico float >= 0.0", "128", "0.0281%", "Advertencia", "Coerción de cadenas alfanuméricas a float64 e imputación con 0.0."),
        ("RC-06", "Estandarización IATA", "Origen, Destino", "Código alfabético de 3 letras", "84", "0.0184%", "Correcto", "Trim de espacios en blanco y conversión a mayúsculas."),
        ("RC-07", "Normalización Geográfica", "Ciudades / Países", "Texto estandarizado en mayúsculas", "0", "0.0%", "Correcto", "Aplicación de uppercase y eliminación de caracteres no imprimibles."),
        ("RC-08", "Dominio de Tráfico", "Tráfico (N/I)", "Pertenencia a {'N', 'I', 'E'}", "0", "0.0%", "Correcto", "Validación estricta de modalidades Nacional, Internacional y Especial."),
        ("RC-09", "Dominio de Tipo de Vuelo", "Tipo Vuelo", "Pertenencia a {'R', 'T', 'C', 'A'}", "0", "0.0%", "Correcto", "Validación de Regular, Taxi Aéreo, Charter y Adicional."),
        ("RC-10", "Identificación de Aerolíneas", "Sigla, Nombre", "Campos no nulos con identificación válida", "0", "0.0%", "Correcto", "Estandarización de 168 razones sociales y 161 siglas OACI.")
    ]

    tbl_qc = doc.add_table(rows=1, cols=6)
    tbl_qc.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr4 = tbl_qc.rows[0].cells
    hdr4[0].text = "ID"
    hdr4[1].text = "Regla de Calidad"
    hdr4[2].text = "Variable Auditada"
    hdr4[3].text = "Afectados"
    hdr4[4].text = "Estado"
    hdr4[5].text = "Tratamiento Aplicado"
    for cell in hdr4:
        set_cell_background(cell, "0F172A")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(8.5)

    for rid, rnom, rvar, rcrit, rafe, rpct, rest, racc in calidad_rows:
        row = tbl_qc.add_row().cells
        row[0].text = rid
        row[1].text = rnom
        row[2].text = f"{rvar}\n({rcrit})"
        row[3].text = f"{rafe}\n({rpct})"
        row[4].text = rest
        row[5].text = racc
        for idx, c in enumerate(row):
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            if rest == "Advertencia":
                set_cell_background(c, "FFFBEB")
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8)

    doc.add_heading("3. Seis Variables Derivadas Estratégicas Creadas", level=2)
    doc.add_paragraph(
        "Para potenciar el análisis analítico y facilitar la visualización en el dashboard, se incorporaron 6 variables derivadas:"
    )

    from app.analytics import get_derived_variables
    vds = get_derived_variables()
    tbl_vds = doc.add_table(rows=1, cols=4)
    tbl_vds.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr5 = tbl_vds.rows[0].cells
    hdr5[0].text = "ID / Variable"
    hdr5[1].text = "Fórmula / Lógica de Cálculo"
    hdr5[2].text = "Tipo de Dato"
    hdr5[3].text = "Utilidad para la Analítica"
    for cell in hdr5:
        set_cell_background(cell, "1E293B")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(9)

    for v in vds:
        row = tbl_vds.add_row().cells
        row[0].text = f"{v['id']}\n{v['nombre']}"
        row[1].text = v['formula']
        row[2].text = v['tipo_dato']
        row[3].text = v['utilidad']
        for c in row:
            set_cell_margins(c, top=80, bottom=80, left=100, right=100)
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(8.5)

    doc.add_page_break()

    # =========================================================================
    # PARTE IV. ANÁLISIS EXPLORATORIO DE DATOS (EDA)
    # =========================================================================
    h4 = doc.add_heading("PARTE IV. ANÁLISIS EXPLORATORIO DE DATOS (EDA)", level=1)
    h4.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_heading("1. Respuestas Cuantitativas a las 8 Preguntas de Negocio", level=2)
    doc.add_paragraph(
        "A continuación se documentan las respuestas empíricas calculadas directamente desde el dataset de 455.787 registros:"
    )

    from app.analytics import get_eda_questions
    edas = get_eda_questions()

    for q in edas:
        p_q = doc.add_paragraph()
        r_qid = p_q.add_run(f"[{q['id']}] {q['pregunta']}\n")
        r_qid.bold = True
        r_qid.font.size = Pt(11)
        r_qid.font.color.rgb = RGBColor(0x02, 0x84, 0xC7)

        p_q.add_run(f"• Variables Involucradas: {', '.join(q['variables'])}\n")
        p_q.add_run(f"• Visualización Recomendada: {q['visualizacion']}\n")
        p_q.add_run(f"• Justificación Técnica: {q['justificacion']}\n")
        
        r_res_lbl = p_q.add_run("• Resultado con Datos Reales: ")
        r_res_lbl.bold = True
        p_q.add_run(f"{q['resultado_real']}\n")

        r_hal_lbl = p_q.add_run("• Principal Hallazgo Empírico: ")
        r_hal_lbl.bold = True
        r_hal_lbl.font.color.rgb = RGBColor(0x05, 0x96, 0x69)
        p_q.add_run(f"{q['hallazgos']}\n")

        r_dec_lbl = p_q.add_run("• Utilidad para la Decisión Gerencial: ")
        r_dec_lbl.bold = True
        r_dec_lbl.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        p_q.add_run(f"{q['utilidad_decisiones']}\n")

    doc.add_heading("2. Storyboard del Dashboard Ejecutivo (5 Niveles)", level=2)
    doc.add_paragraph(
        "El Dashboard Ejecutivo se estructuró siguiendo un modelo de visualización progresiva en 5 capas:"
    )

    from app.analytics import get_storyboard_levels
    sbs = get_storyboard_levels()
    for sb in sbs:
        p_sb = doc.add_paragraph()
        r_sb_lvl = p_sb.add_run(f"{sb['nivel']} — {sb['titulo']}\n")
        r_sb_lvl.bold = True
        r_sb_lvl.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        p_sb.add_run(f"• Objetivo: {sb['objetivo']}\n")
        p_sb.add_run(f"• Componentes y Visualizaciones: {'; '.join(sb['componentes'])}\n")
        p_sb.add_run(f"• Decisión que Respalda: {sb['decision_apoyada']}\n")

    doc.add_page_break()

    # =========================================================================
    # CONCLUSIONES Y RECOMENDACIONES ESTRATÉGICAS
    # =========================================================================
    h_conc = doc.add_heading("CONCLUSIONES Y RECOMENDACIONES ESTRATÉGICAS", level=1)
    h_conc.runs[0].font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    doc.add_paragraph(
        "1. Solidez y Resiliencia en la Recuperación Aérea:\n"
        "La movilidad aérea en Colombia experimentó un rebote contundente pospandemia, pasando de 2.127.535 pasajeros en 2020 a 6.406.320 en 2025 "
        "(un incremento superior al 201%), lo que ratifica la vigencia y alta elasticidad del transporte aéreo como motor de la economía colombiana.\n\n"
        "2. Urgencia de Descentralización Aeroportuaria:\n"
        "La concentración de más del 55% del tráfico de pasajeros en Bogotá (El Dorado) y Rionegro (José María Córdova) evidencia un modelo "
        "fuertemente radial que genera vulnerabilidad operacional ante contingencias climáticas. Se recomienda a la Aerocivil estructurar incentivos "
        "tarifarios y de derechos de tráfico para fomentar rutas interregionales directas 'punto a punto' (ej. Cali–Cartagena, Medellín–Bucaramanga, Barranquilla–Pereira).\n\n"
        "3. Rol Crítico y Silencioso del Taxi Aéreo en Logística:\n"
        "A pesar de que el Taxi Aéreo solo transporta el 5.43% de los pasajeros, canaliza el 37.65% de todo el tonelaje de carga del país (8.953,7 Toneladas), "
        "constituyendo la columna vertebral de abastecimiento y correo para la Orinoquía, Amazonía y litoral pacífico. Se sugiere mantener políticas "
        "regulatorias flexibles que protejan esta modalidad no regular.\n\n"
        "4. Institucionalización de la Gobernanza y Calidad del Dato:\n"
        "Si bien la base de datos presenta una completitud global del 99.98%, los 52 nulos en pasajeros, 70 registros duplicados y las anomalías de escala "
        "decimal en la variable Año justifican la adopción permanente del pipeline ETL automatizado desarrollado en este proyecto, asegurando que los "
        "boletines estadísticos oficiales cuenten con certificación de calidad previa.\n\n"
        "5. Valor Transformador del Dashboard Ejecutivo:\n"
        "La aplicación web interactiva desplegada en esta consultoría dota a la Aeronáutica Civil de una herramienta gerencial moderna, intuitiva y "
        "basada en evidencia real, lista para ser presentada formalmente y apoyar la toma de decisiones estratégicas del sector."
    )

    doc.save(output_path)
    print(f"[DOCX] Documento Word exclusivo y personalizado generado en: {output_path}")
    return output_path

if __name__ == '__main__':
    generate_docx_report()
