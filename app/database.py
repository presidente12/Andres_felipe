"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
MÓDULO DE BASE DE DATOS Y CONSULTAS AGREGADAS DE ALTO RENDIMIENTO
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
================================================================================
"""

import os
import sqlite3
import pandas as pd
from typing import Dict, Any, List, Optional

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'processed', 'transporte_aereo.db')

def get_db_connection():
    """Retorna una conexión a la base de datos SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def build_where_clause(filters: Dict[str, Any]) -> tuple[str, list]:
    """Construye la cláusula WHERE parametrizada a partir de los filtros."""
    conditions = []
    params = []

    if not filters:
        return "", []

    if filters.get('ano') and filters['ano'] != 'all':
        try:
            conditions.append('Año = ?')
            params.append(int(filters['ano']))
        except ValueError:
            pass

    if filters.get('mes') and filters['mes'] != 'all':
        try:
            conditions.append('"Número de Mes" = ?')
            params.append(int(filters['mes']))
        except ValueError:
            pass

    if filters.get('trafico') and filters['trafico'] != 'all':
        conditions.append('"Tráfico (N/I)" = ?')
        params.append(filters['trafico'])

    if filters.get('tipo_vuelo') and filters['tipo_vuelo'] != 'all':
        conditions.append('"Tipo Vuelo" = ?')
        params.append(filters['tipo_vuelo'])

    if filters.get('empresa') and filters['empresa'] != 'all':
        conditions.append('Nombre = ?')
        params.append(filters['empresa'])

    if filters.get('ciudad_origen') and filters['ciudad_origen'] != 'all':
        conditions.append('"Ciudad Origen" = ?')
        params.append(filters['ciudad_origen'])

    if filters.get('ciudad_destino') and filters['ciudad_destino'] != 'all':
        conditions.append('"Ciudad Destino" = ?')
        params.append(filters['ciudad_destino'])

    if filters.get('pais_origen') and filters['pais_origen'] != 'all':
        conditions.append('"Pais Origen" = ?')
        params.append(filters['pais_origen'])

    if filters.get('pais_destino') and filters['pais_destino'] != 'all':
        conditions.append('"Pais Destino" = ?')
        params.append(filters['pais_destino'])

    if filters.get('search'):
        search_term = f"%{filters['search']}%"
        conditions.append('(Nombre LIKE ? OR "Sigla Empresa" LIKE ? OR Origen LIKE ? OR Destino LIKE ? OR "Ciudad Origen" LIKE ? OR "Ciudad Destino" LIKE ?)')
        params.extend([search_term] * 6)

    where_clause = f"WHERE {' AND '.join(conditions)}" if conditions else ""
    return where_clause, params

def get_filter_options() -> Dict[str, List[Any]]:
    """Obtiene los valores únicos para poblar los selectores de filtros del dashboard."""
    conn = get_db_connection()
    cur = conn.cursor()

    anos = [r[0] for r in cur.execute('SELECT DISTINCT Año FROM vuelos ORDER BY Año ASC').fetchall() if r[0]]
    empresas = [r[0] for r in cur.execute('SELECT DISTINCT Nombre FROM vuelos WHERE Nombre != "" ORDER BY Nombre ASC').fetchall() if r[0]]
    ciudades_orig = [r[0] for r in cur.execute('SELECT DISTINCT "Ciudad Origen" FROM vuelos WHERE "Ciudad Origen" != "" ORDER BY "Ciudad Origen" ASC').fetchall() if r[0]]
    ciudades_dest = [r[0] for r in cur.execute('SELECT DISTINCT "Ciudad Destino" FROM vuelos WHERE "Ciudad Destino" != "" ORDER BY "Ciudad Destino" ASC').fetchall() if r[0]]
    paises_orig = [r[0] for r in cur.execute('SELECT DISTINCT "Pais Origen" FROM vuelos WHERE "Pais Origen" != "" ORDER BY "Pais Origen" ASC').fetchall() if r[0]]
    paises_dest = [r[0] for r in cur.execute('SELECT DISTINCT "Pais Destino" FROM vuelos WHERE "Pais Destino" != "" ORDER BY "Pais Destino" ASC').fetchall() if r[0]]

    conn.close()

    return {
        "anos": anos,
        "meses": [
            {"id": 1, "nombre": "Enero"}, {"id": 2, "nombre": "Febrero"},
            {"id": 3, "nombre": "Marzo"}, {"id": 4, "nombre": "Abril"},
            {"id": 5, "nombre": "Mayo"}, {"id": 6, "nombre": "Junio"},
            {"id": 7, "nombre": "Julio"}, {"id": 8, "nombre": "Agosto"},
            {"id": 9, "nombre": "Septiembre"}, {"id": 10, "nombre": "Octubre"},
            {"id": 11, "nombre": "Noviembre"}, {"id": 12, "nombre": "Diciembre"}
        ],
        "trafico": [
            {"id": "N", "nombre": "Nacional"},
            {"id": "I", "nombre": "Internacional"},
            {"id": "E", "nombre": "Especial"}
        ],
        "tipo_vuelo": [
            {"id": "R", "nombre": "Regular"},
            {"id": "T", "nombre": "Taxi Aéreo"},
            {"id": "C", "nombre": "Charter"},
            {"id": "A", "nombre": "Adicional"}
        ],
        "empresas": empresas,
        "ciudades_origen": ciudades_orig,
        "ciudades_destino": ciudades_dest,
        "paises_origen": paises_orig,
        "paises_destino": paises_dest
    }

def get_kpis(filters: Dict[str, Any]) -> Dict[str, Any]:
    """Calcula los KPIs ejecutivos dinámicos según los filtros aplicados."""
    where_sql, params = build_where_clause(filters)
    conn = get_db_connection()
    cur = conn.cursor()

    query = f"""
    SELECT 
        COUNT(*) as total_vuelos,
        COALESCE(SUM(Pasajeros), 0) as total_pasajeros,
        COALESCE(SUM("Carga_Correo (Kg)"), 0) as total_carga_kg,
        COALESCE(SUM(Carga_Ton), 0) as total_carga_ton,
        COUNT(DISTINCT Nombre) as total_empresas,
        COUNT(DISTINCT Ruta_IATA) as total_rutas,
        COUNT(DISTINCT Origen) as total_aeropuertos_orig,
        COUNT(DISTINCT Destino) as total_aeropuertos_dest
    FROM vuelos
    {where_sql}
    """
    row = cur.execute(query, params).fetchone()
    conn.close()

    total_vuelos = row['total_vuelos'] or 0
    total_pax = row['total_pasajeros'] or 0
    total_carga_ton = row['total_carga_ton'] or 0.0
    total_carga_kg = row['total_carga_kg'] or 0.0
    total_empresas = row['total_empresas'] or 0
    total_rutas = row['total_rutas'] or 0

    pax_por_vuelo = round(total_pax / total_vuelos, 1) if total_vuelos > 0 else 0
    carga_por_vuelo = round(total_carga_kg / total_vuelos, 1) if total_vuelos > 0 else 0

    return {
        "total_pasajeros": int(total_pax),
        "total_carga_ton": float(round(total_carga_ton, 2)),
        "total_carga_kg": float(round(total_carga_kg, 2)),
        "total_operaciones": int(total_vuelos),
        "total_empresas": int(total_empresas),
        "total_rutas": int(total_rutas),
        "promedio_pax_vuelo": pax_por_vuelo,
        "promedio_carga_vuelo_kg": carga_por_vuelo
    }

def get_charts_data(filters: Dict[str, Any]) -> Dict[str, Any]:
    """Genera las visualizaciones agregadas para el dashboard ejecutivo."""
    where_sql, params = build_where_clause(filters)
    conn = get_db_connection()
    cur = conn.cursor()

    # 1. Evolución Temporal Anual
    q_anual = f"""
    SELECT 
        Año as ano,
        COUNT(*) as total_vuelos,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton
    FROM vuelos
    {where_sql}
    GROUP BY Año
    ORDER BY Año ASC
    """
    rows_anual = cur.execute(q_anual, params).fetchall()
    anual_data = [{"ano": r['ano'], "pasajeros": int(r['pasajeros'] or 0), "vuelos": int(r['total_vuelos'] or 0), "carga_ton": float(r['carga_ton'] or 0)} for r in rows_anual]

    # 2. Evolución Temporal Mensual (o Periodo_Año_Mes)
    q_mensual = f"""
    SELECT 
        Periodo_Año_Mes as periodo,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton,
        COUNT(*) as vuelos
    FROM vuelos
    {where_sql}
    GROUP BY Periodo_Año_Mes
    ORDER BY Periodo_Año_Mes ASC
    """
    rows_mensual = cur.execute(q_mensual, params).fetchall()
    mensual_data = [{"periodo": r['periodo'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0), "vuelos": int(r['vuelos'] or 0)} for r in rows_mensual]

    # 3. Top 10 Aerolíneas / Empresas
    q_empresas = f"""
    SELECT 
        Nombre as empresa,
        "Sigla Empresa" as sigla,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton,
        COUNT(*) as vuelos
    FROM vuelos
    {where_sql}
    GROUP BY Nombre
    ORDER BY pasajeros DESC
    LIMIT 10
    """
    rows_empresas = cur.execute(q_empresas, params).fetchall()
    top_empresas = [{"empresa": r['empresa'], "sigla": r['sigla'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0), "vuelos": int(r['vuelos'] or 0)} for r in rows_empresas]

    # 4. Distribución por Tipo de Tráfico (N, I, E)
    q_trafico = f"""
    SELECT 
        "Tráfico (N/I)" as codigo,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton,
        COUNT(*) as vuelos
    FROM vuelos
    {where_sql}
    GROUP BY "Tráfico (N/I)"
    ORDER BY pasajeros DESC
    """
    rows_trafico = cur.execute(q_trafico, params).fetchall()
    trafico_names = {"N": "Nacional", "I": "Internacional", "E": "Especial"}
    trafico_data = [{"codigo": r['codigo'], "nombre": trafico_names.get(r['codigo'], r['codigo']), "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0), "vuelos": int(r['vuelos'] or 0)} for r in rows_trafico]

    # 5. Distribución por Tipo de Vuelo (R, T, C, A)
    q_tipo_vuelo = f"""
    SELECT 
        "Tipo Vuelo" as codigo,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton,
        COUNT(*) as vuelos
    FROM vuelos
    {where_sql}
    GROUP BY "Tipo Vuelo"
    ORDER BY pasajeros DESC
    """
    rows_tipo_vuelo = cur.execute(q_tipo_vuelo, params).fetchall()
    tipo_vuelo_names = {"R": "Regular", "T": "Taxi Aéreo", "C": "Charter", "A": "Adicional"}
    tipo_vuelo_data = [{"codigo": r['codigo'], "nombre": tipo_vuelo_names.get(r['codigo'], r['codigo']), "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0), "vuelos": int(r['vuelos'] or 0)} for r in rows_tipo_vuelo]

    # 6. Top 10 Ciudades Origen
    q_ciudades_orig = f"""
    SELECT 
        "Ciudad Origen" as ciudad,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton
    FROM vuelos
    {where_sql}
    GROUP BY "Ciudad Origen"
    ORDER BY pasajeros DESC
    LIMIT 10
    """
    rows_ciudades_orig = cur.execute(q_ciudades_orig, params).fetchall()
    top_ciudades_origen = [{"ciudad": r['ciudad'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0)} for r in rows_ciudades_orig]

    # 7. Top 10 Ciudades Destino
    q_ciudades_dest = f"""
    SELECT 
        "Ciudad Destino" as ciudad,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton
    FROM vuelos
    {where_sql}
    GROUP BY "Ciudad Destino"
    ORDER BY pasajeros DESC
    LIMIT 10
    """
    rows_ciudades_dest = cur.execute(q_ciudades_dest, params).fetchall()
    top_ciudades_destino = [{"ciudad": r['ciudad'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0)} for r in rows_ciudades_dest]

    # 8. Top 10 Países Destino
    q_paises_dest = f"""
    SELECT 
        "Pais Destino" as pais,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton
    FROM vuelos
    {where_sql}
    GROUP BY "Pais Destino"
    ORDER BY pasajeros DESC
    LIMIT 10
    """
    rows_paises_dest = cur.execute(q_paises_dest, params).fetchall()
    top_paises_destino = [{"pais": r['pais'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0)} for r in rows_paises_dest]

    # 9. Top 10 Países Origen
    q_paises_orig = f"""
    SELECT 
        "Pais Origen" as pais,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton
    FROM vuelos
    {where_sql}
    GROUP BY "Pais Origen"
    ORDER BY pasajeros DESC
    LIMIT 10
    """
    rows_paises_orig = cur.execute(q_paises_orig, params).fetchall()
    top_paises_origen = [{"pais": r['pais'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0)} for r in rows_paises_orig]

    # 10. Top 15 Rutas Más Transitadas
    q_rutas = f"""
    SELECT 
        Ruta_IATA as ruta,
        Ruta_Ciudad as ruta_ciudad,
        SUM(Pasajeros) as pasajeros,
        ROUND(SUM(Carga_Ton), 2) as carga_ton,
        COUNT(*) as vuelos
    FROM vuelos
    {where_sql}
    GROUP BY Ruta_IATA
    ORDER BY pasajeros DESC
    LIMIT 15
    """
    rows_rutas = cur.execute(q_rutas, params).fetchall()
    top_rutas = [{"ruta": r['ruta'], "ruta_ciudad": r['ruta_ciudad'], "pasajeros": int(r['pasajeros'] or 0), "carga_ton": float(r['carga_ton'] or 0), "vuelos": int(r['vuelos'] or 0)} for r in rows_rutas]

    # 11. Distribución por Categoría de Movilidad
    q_movilidad = f"""
    SELECT 
        Categoria_Movilidad as categoria,
        COUNT(*) as vuelos,
        SUM(Pasajeros) as pasajeros
    FROM vuelos
    {where_sql}
    GROUP BY Categoria_Movilidad
    ORDER BY vuelos DESC
    """
    rows_movilidad = cur.execute(q_movilidad, params).fetchall()
    movilidad_data = [{"categoria": r['categoria'], "vuelos": int(r['vuelos'] or 0), "pasajeros": int(r['pasajeros'] or 0)} for r in rows_movilidad]

    conn.close()

    return {
        "anual": anual_data,
        "mensual": mensual_data,
        "empresas": top_empresas,
        "trafico": trafico_data,
        "tipo_vuelo": tipo_vuelo_data,
        "ciudades_origen": top_ciudades_origen,
        "ciudades_destino": top_ciudades_destino,
        "paises_origen": top_paises_origen,
        "paises_destino": top_paises_destino,
        "rutas": top_rutas,
        "movilidad": movilidad_data
    }

def get_paginated_data(
    filters: Dict[str, Any],
    page: int = 1,
    page_size: int = 50,
    sort_by: str = "Año",
    sort_order: str = "DESC"
) -> Dict[str, Any]:
    """Retorna una página de datos de la tabla de vuelos con ordenamiento y filtros."""
    where_sql, params = build_where_clause(filters)
    offset = (page - 1) * page_size

    # Validar columna de ordenamiento
    allowed_cols = [
        "Año", "Número de Mes", "Sigla Empresa", "Nombre", "Origen", "Destino",
        "Ciudad Origen", "Ciudad Destino", "Pais Origen", "Pais Destino",
        "Tráfico (N/I)", "Tipo Vuelo", "Pasajeros", "Carga_Correo (Kg)", "Carga_Ton",
        "Periodo_Año_Mes", "Ruta_IATA"
    ]
    if sort_by not in allowed_cols:
        sort_by = "Año"
    order_dir = "DESC" if sort_order.upper() == "DESC" else "ASC"

    conn = get_db_connection()
    cur = conn.cursor()

    count_query = f"SELECT COUNT(*) as total FROM vuelos {where_sql}"
    total_records = cur.execute(count_query, params).fetchone()['total']

    data_query = f"""
    SELECT 
        Año,
        "Número de Mes" as Mes,
        Mes_Nombre,
        "Sigla Empresa" as Sigla,
        Nombre as Empresa,
        Origen,
        "Ciudad Origen" as Ciudad_Origen,
        "Pais Origen" as Pais_Origen,
        Destino,
        "Ciudad Destino" as Ciudad_Destino,
        "Pais Destino" as Pais_Destino,
        "Tráfico (N/I)" as Trafico,
        "Tipo Vuelo" as Tipo_Vuelo,
        Pasajeros,
        "Carga_Correo (Kg)" as Carga_Kg,
        Carga_Ton,
        Ruta_IATA,
        Categoria_Movilidad
    FROM vuelos
    {where_sql}
    ORDER BY "{sort_by}" {order_dir}
    LIMIT ? OFFSET ?
    """
    query_params = params + [page_size, offset]
    rows = cur.execute(data_query, query_params).fetchall()
    conn.close()

    items = [dict(r) for r in rows]
    total_pages = (total_records + page_size - 1) // page_size if total_records > 0 else 1

    return {
        "items": items,
        "total_records": total_records,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages
    }
