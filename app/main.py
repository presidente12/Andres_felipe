"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
SERVIDOR PRINCIPAL FASTAPI / BACKEND REST API
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
Docente: MG. ANDREW ARNEDO PERTUZ
Institución: Corporación Universitaria Rafael Núñez
================================================================================
"""

import os
import io
import json
import sqlite3
import pandas as pd
from typing import Optional

from fastapi import FastAPI, Query, HTTPException, Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.database import (
    get_db_connection,
    get_filter_options,
    get_kpis,
    get_charts_data,
    get_paginated_data,
    build_where_clause,
    DB_PATH
)
from app.analytics import (
    get_data_dictionary,
    get_derived_variables,
    get_kpi_definitions,
    get_user_profiles,
    get_functional_requirements,
    get_eda_questions,
    get_storyboard_levels
)
from app.report_data import get_full_report_content
from app.etl_engine import run_etl
from scripts.export_docs import generate_docx_report

app = FastAPI(
    title="Aeronáutica Civil de Colombia - Sistema BI & Visualización",
    description="Aplicación web profesional para el análisis y visualización del transporte aéreo comercial (2020-2026)",
    version="2.0.0"
)

# Habilitar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATIC_DIR = os.path.join(BASE_DIR, 'static')
SUMMARY_PATH = os.path.join(BASE_DIR, 'data', 'processed', 'summary_metrics.json')

# Validar que exista la base de datos; si no, correr ETL inicial
if not os.path.exists(DB_PATH) or not os.path.exists(SUMMARY_PATH):
    print("[SERVER] Base de datos o resumen no encontrado. Ejecutando ETL inicial...")
    run_etl(force_recompute=False)

def load_summary():
    if os.path.exists(SUMMARY_PATH):
        with open(SUMMARY_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

# =============================================================================
# ENDPOINTS REST API
# =============================================================================

@app.get("/api/health")
def health_check():
    return {"status": "ok", "app": "Aerocivil BI Dashboard", "student": "ANDRES FELIPE TEJEDOR FIGUEROA"}

@app.get("/api/stats")
def get_dataset_stats():
    """Retorna las estadísticas maestras del dataset y metadatos del estudiante."""
    summary = load_summary()
    return summary

@app.get("/api/filter_options")
def get_filters():
    """Retorna las opciones únicas para poblar los selectores de filtros."""
    return get_filter_options()

@app.get("/api/kpis")
def get_kpis_endpoint(
    ano: Optional[str] = Query(None),
    mes: Optional[str] = Query(None),
    trafico: Optional[str] = Query(None),
    tipo_vuelo: Optional[str] = Query(None),
    empresa: Optional[str] = Query(None),
    ciudad_origen: Optional[str] = Query(None),
    ciudad_destino: Optional[str] = Query(None),
    pais_origen: Optional[str] = Query(None),
    pais_destino: Optional[str] = Query(None),
    search: Optional[str] = Query(None)
):
    """Calcula los KPIs ejecutivos dinámicos según los filtros activos."""
    filters = {
        "ano": ano, "mes": mes, "trafico": trafico, "tipo_vuelo": tipo_vuelo,
        "empresa": empresa, "ciudad_origen": ciudad_origen, "ciudad_destino": ciudad_destino,
        "pais_origen": pais_origen, "pais_destino": pais_destino, "search": search
    }
    return get_kpis(filters)

@app.get("/api/charts")
def get_charts_endpoint(
    ano: Optional[str] = Query(None),
    mes: Optional[str] = Query(None),
    trafico: Optional[str] = Query(None),
    tipo_vuelo: Optional[str] = Query(None),
    empresa: Optional[str] = Query(None),
    ciudad_origen: Optional[str] = Query(None),
    ciudad_destino: Optional[str] = Query(None),
    pais_origen: Optional[str] = Query(None),
    pais_destino: Optional[str] = Query(None),
    search: Optional[str] = Query(None)
):
    """Genera las visualizaciones agregadas para el dashboard ejecutivo."""
    filters = {
        "ano": ano, "mes": mes, "trafico": trafico, "tipo_vuelo": tipo_vuelo,
        "empresa": empresa, "ciudad_origen": ciudad_origen, "ciudad_destino": ciudad_destino,
        "pais_origen": pais_origen, "pais_destino": pais_destino, "search": search
    }
    return get_charts_data(filters)

@app.get("/api/quality")
def get_quality_endpoint():
    """Retorna las 10 reglas de calidad de datos y los resultados de auditoría."""
    summary = load_summary()
    return {
        "reglas": summary.get("quality_audit", []),
        "stats": summary.get("dataset_stats", {})
    }

@app.get("/api/etl")
def get_etl_endpoint():
    """Retorna la documentación y especificaciones del proceso ETL y variables derivadas."""
    return {
        "variables_derivadas": get_derived_variables(),
        "diccionario": get_data_dictionary()
    }

@app.get("/api/eda")
def get_eda_endpoint():
    """Retorna las preguntas de negocio estratégicas con respuestas empíricas reales."""
    return {
        "preguntas": get_eda_questions()
    }

@app.get("/api/storyboard")
def get_storyboard_endpoint():
    """Retorna la estructura y niveles del Storyboard Ejecutivo."""
    return {
        "niveles": get_storyboard_levels()
    }

@app.get("/api/kpi_definitions")
def get_kpi_def_endpoint():
    """Retorna las fichas técnicas metodológicas de los KPIs."""
    return {
        "kpis": get_kpi_definitions()
    }

@app.get("/api/report")
def get_report_endpoint():
    """Retorna la estructura completa del Informe Técnico oficial parametrizado."""
    summary = load_summary()
    return get_full_report_content(
        dataset_stats=summary.get("dataset_stats"),
        quality_audit=summary.get("quality_audit")
    )

@app.get("/api/data")
def get_data_endpoint(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=10, le=500),
    sort_by: str = Query("Año"),
    sort_order: str = Query("DESC"),
    ano: Optional[str] = Query(None),
    mes: Optional[str] = Query(None),
    trafico: Optional[str] = Query(None),
    tipo_vuelo: Optional[str] = Query(None),
    empresa: Optional[str] = Query(None),
    ciudad_origen: Optional[str] = Query(None),
    ciudad_destino: Optional[str] = Query(None),
    pais_origen: Optional[str] = Query(None),
    pais_destino: Optional[str] = Query(None),
    search: Optional[str] = Query(None)
):
    """Retorna una página de datos de la tabla de vuelos con ordenamiento y filtros."""
    filters = {
        "ano": ano, "mes": mes, "trafico": trafico, "tipo_vuelo": tipo_vuelo,
        "empresa": empresa, "ciudad_origen": ciudad_origen, "ciudad_destino": ciudad_destino,
        "pais_origen": pais_origen, "pais_destino": pais_destino, "search": search
    }
    return get_paginated_data(filters, page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order)

@app.get("/api/export/csv")
def export_csv(
    ano: Optional[str] = Query(None),
    mes: Optional[str] = Query(None),
    trafico: Optional[str] = Query(None),
    tipo_vuelo: Optional[str] = Query(None),
    empresa: Optional[str] = Query(None),
    ciudad_origen: Optional[str] = Query(None),
    ciudad_destino: Optional[str] = Query(None),
    pais_origen: Optional[str] = Query(None),
    pais_destino: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    limit: int = Query(5000, le=50000)
):
    """Exporta los registros filtrados a formato CSV."""
    filters = {
        "ano": ano, "mes": mes, "trafico": trafico, "tipo_vuelo": tipo_vuelo,
        "empresa": empresa, "ciudad_origen": ciudad_origen, "ciudad_destino": ciudad_destino,
        "pais_origen": pais_origen, "pais_destino": pais_destino, "search": search
    }
    where_sql, params = build_where_clause(filters)
    conn = get_db_connection()
    query = f"SELECT * FROM vuelos {where_sql} LIMIT {limit}"
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()

    stream = io.StringIO()
    df.to_csv(stream, index=False, encoding='utf-8-sig')
    response = StreamingResponse(iter([stream.getvalue()]), media_type="text/csv")
    response.headers["Content-Disposition"] = "attachment; filename=vuelos_aerocivil_filtrado.csv"
    return response

@app.get("/api/export/docx")
def export_docx():
    """Genera y descarga el informe técnico en formato Word (.docx)."""
    docx_path = os.path.join(BASE_DIR, 'data', 'processed', 'Informe_Tecnico_Aeronautica_Civil_Tejedor.docx')
    if not os.path.exists(docx_path):
        generate_docx_report(docx_path)
    
    return FileResponse(
        docx_path,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename="Informe_Tecnico_Aeronautica_Civil_Tejedor.docx"
    )

# =============================================================================
# RUTAS DE ARCHIVOS ESTÁTICOS Y FRONTEND
# =============================================================================
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
def serve_index():
    index_file = os.path.join(STATIC_DIR, 'index.html')
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return JSONResponse({"message": "Frontend en construcción"})
