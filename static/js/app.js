/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * ORQUESTADOR PRINCIPAL DE LA APLICACIÓN WEB
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * Docente: MG. ANDREW ARNEDO PERTUZ
 * Institución: Corporación Universitaria Rafael Núñez
 * ==============================================================================
 */

const App = {
  currentView: 'inicio',

  async init() {
    this.bindNavigation();
    await this.loadHomeStats();

    // Inicializar submódulos
    DashboardModule.init();
    QualityModule.init();
    EDAModule.init();
    ReportModule.init();
    DataTableModule.init();

    // Comprobar hash en URL
    const hash = window.location.hash.replace('#', '');
    if (hash && document.getElementById(`view-${hash}`)) {
      this.switchView(hash);
    } else {
      this.switchView('inicio');
    }
  },

  bindNavigation() {
    document.querySelectorAll('.nav-item[data-view]').forEach(item => {
      item.addEventListener('click', (e) => {
        e.preventDefault();
        const view = item.getAttribute('data-view');
        this.switchView(view);
      });
    });

    // Botones de acción rápida en Home
    document.querySelectorAll('[data-goto-view]').forEach(btn => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        const view = btn.getAttribute('data-goto-view');
        this.switchView(view);
      });
    });
  },

  switchView(viewName) {
    this.currentView = viewName;
    window.location.hash = viewName;

    // Actualizar clases activas en navegación
    document.querySelectorAll('.nav-item').forEach(item => {
      if (item.getAttribute('data-view') === viewName) {
        item.classList.add('active');
      } else {
        item.classList.remove('active');
      }
    });

    // Mostrar sección correspondiente
    document.querySelectorAll('.view-section').forEach(sec => {
      sec.classList.remove('active');
    });

    const targetSec = document.getElementById(`view-${viewName}`);
    if (targetSec) {
      targetSec.classList.add('active');
    }

    // Actualizar títulos del topbar
    const titleMap = {
      'inicio': { title: 'Portal Principal', sub: 'Sistema BI y Analítica de Datos Aeronáuticos' },
      'dashboard': { title: 'Dashboard Ejecutivo', sub: 'Monitoreo Interactivo del Transporte Aéreo' },
      'calidad': { title: 'Calidad y Gobernanza de Datos', sub: 'Auditoría de 10 Reglas de Calidad y Limpieza' },
      'etl': { title: 'Pipeline ETL & Preparación', sub: 'Extracción, Transformación, Carga y Variables Derivadas' },
      'eda': { title: 'Análisis Exploratorio (EDA)', sub: 'Respuestas a Preguntas de Negocio con Datos Reales' },
      'kpis': { title: 'Indicadores Estratégicos (KPIs)', sub: 'Fichas Metodológicas y Métricas Cuantitativas' },
      'preguntas': { title: 'Preguntas de Negocio', sub: 'Inmersión y Justificación de Preguntas Estratégicas' },
      'storyboard': { title: 'Storyboard Ejecutivo', sub: 'Arquitectura de Decisión en 5 Niveles' },
      'informe': { title: 'Informe Técnico Oficial', sub: 'Documento Académico y Metodológico Completo' },
      'datos': { title: 'Explorador Tabular de Datos', sub: 'Consulta Paginada y Búsqueda sobre 455,787 Registros' }
    };

    const headerInfo = titleMap[viewName] || { title: 'Aeronáutica Civil', sub: 'BI Dashboard' };
    const pageTitle = document.getElementById('topbar-page-title');
    const pageSub = document.getElementById('topbar-page-sub');
    if (pageTitle) pageTitle.innerText = headerInfo.title;
    if (pageSub) pageSub.innerText = headerInfo.sub;

    window.scrollTo({ top: 0, behavior: 'smooth' });
  },

  async loadHomeStats() {
    try {
      const res = await fetch('/api/stats');
      const data = await res.json();
      const stats = data.dataset_stats || {};

      const elReg = document.getElementById('home-total-reg');
      if (elReg) elReg.innerText = (stats.total_registros || 455787).toLocaleString();

      const elPax = document.getElementById('home-total-pax');
      if (elPax) elPax.innerText = (stats.total_pasajeros || 28985163).toLocaleString();

      const elCarga = document.getElementById('home-total-carga');
      if (elCarga) elCarga.innerText = (stats.total_carga_ton || 23784.47).toLocaleString() + ' Ton';

      const elEmp = document.getElementById('home-total-empresas');
      if (elEmp) elEmp.innerText = (stats.empresas_nombres || 168).toLocaleString();

      const elRutas = document.getElementById('home-total-rutas');
      if (elRutas) elRutas.innerText = (stats.rutas_iata_unicas || 13652).toLocaleString();

      const elAeroOrig = document.getElementById('home-total-aero-orig');
      if (elAeroOrig) elAeroOrig.innerText = (stats.aeropuertos_origen || 1227).toLocaleString();

      const elAeroDest = document.getElementById('home-total-aero-dest');
      if (elAeroDest) elAeroDest.innerText = (stats.aeropuertos_destino || 1231).toLocaleString();

      const elCiudades = document.getElementById('home-total-ciudades');
      if (elCiudades) elCiudades.innerText = (stats.ciudades_origen || 825).toLocaleString();

      const elPeriodo = document.getElementById('home-periodo');
      if (elPeriodo) elPeriodo.innerText = `${stats.periodo_min || 2020} - ${stats.periodo_max || 2026}`;
    } catch (err) {
      console.error('Error cargando estadísticas de inicio:', err);
    }
  }
};

document.addEventListener('DOMContentLoaded', () => {
  App.init();
});
