"""
================================================================================
AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA Y BI
LANZADOR PRINCIPAL DEL SERVIDOR WEB
Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
================================================================================
"""

import sys
import webbrowser
import threading
import time
import uvicorn

def open_browser():
    time.sleep(1.5)
    print("\n[OK] Abriendo navegador web en: http://127.0.0.1:8000 ...")
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == '__main__':
    print("==================================================================")
    print("   AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA DE ANALÍTICA & BI      ")
    print("   Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA                     ")
    print("   Docente:    MG. ANDREW ARNEDO PERTUZ                           ")
    print("   Institución: Corporación Universitaria Rafael Núñez (2026)     ")
    print("==================================================================")
    
    # Iniciar hilo para abrir el navegador automáticamente
    threading.Thread(target=open_browser, daemon=True).start()

    # Iniciar servidor Uvicorn en el puerto 8000
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False, log_level="info")
