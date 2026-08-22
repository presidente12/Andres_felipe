/**
 * ==============================================================================
 * AERONÁUTICA CIVIL DE COLOMBIA - SISTEMA BI & ANALÍTICA DE DATOS
 * MÓDULO DEL DASHBOARD EJECUTIVO Y FILTROS REACTIVOS
 * Estudiante: ANDRES FELIPE TEJEDOR FIGUEROA
 * ==============================================================================
 */

const DashboardModule = {
  currentFilters: {
    ano: 'all',
    mes: 'all',
    trafico: 'all',
    tipo_vuelo: 'all',
    empresa: 'all',
    ciudad_origen: 'all',
    ciudad_destino: 'all',
    pais_origen: 'all',
    pais_destino: 'all',
    search: ''
  },

  async init() {
    await this.loadFilters();
    this.bindFilterEvents();
    await this.refresh();
  },

  async loadFilters() {
    try {
      const res = await fetch('/api/filter_options');
      const data = await res.json();

      // Poblar Años
      const selAno = document.getElementById('filter-ano');
      if (selAno) {
        selAno.innerHTML = '<option value="all">Todos los Años (2020-2026)</option>' +
          data.anos.map(a => `<option value="${a}">${a}</option>`).join('');
      }

      // Poblar Meses
      const selMes = document.getElementById('filter-mes');
      if (selMes) {
        selMes.innerHTML = '<option value="all">Todos los Meses</option>' +
          data.meses.map(m => `<option value="${m.id}">${m.nombre}</option>`).join('');
      }

      // Poblar Tráfico
      const selTrafico = document.getElementById('filter-trafico');
      if (selTrafico) {
        selTrafico.innerHTML = '<option value="all">Todos los Tráficos (N/I/E)</option>' +
          data.trafico.map(t => `<option value="${t.id}">${t.nombre}</option>`).join('');
      }

      // Poblar Tipo Vuelo
      const selTipoVuelo = document.getElementById('filter-tipo-vuelo');
      if (selTipoVuelo) {
        selTipoVuelo.innerHTML = '<option value="all">Todos los Tipos de Vuelo</option>' +
          data.tipo_vuelo.map(v => `<option value="${v.id}">${v.nombre}</option>`).join('');
      }

      // Poblar Empresas
      const selEmpresa = document.getElementById('filter-empresa');
      if (selEmpresa) {
        selEmpresa.innerHTML = '<option value="all">Todas las Aerolíneas</option>' +
          data.empresas.map(e => `<option value="${e}">${e}</option>`).join('');
      }

      // Poblar Ciudades Origen
      const selCiudadOrig = document.getElementById('filter-ciudad-orig');
      if (selCiudadOrig) {
        selCiudadOrig.innerHTML = '<option value="all">Todas las Ciudades Origen</option>' +
          data.ciudades_origen.slice(0, 100).map(c => `<option value="${c}">${c}</option>`).join('');
      }

      // Poblar Ciudades Destino
      const selCiudadDest = document.getElementById('filter-ciudad-dest');
      if (selCiudadDest) {
        selCiudadDest.innerHTML = '<option value="all">Todas las Ciudades Destino</option>' +
          data.ciudades_destino.slice(0, 100).map(c => `<option value="${c}">${c}</option>`).join('');
      }

      // Poblar Países Destino
      const selPaisDest = document.getElementById('filter-pais-dest');
      if (selPaisDest) {
        selPaisDest.innerHTML = '<option value="all">Todos los Países Destino</option>' +
          data.paises_destino.slice(0, 100).map(p => `<option value="${p}">${p}</option>`).join('');
      }
    } catch (err) {
      console.error('Error cargando filtros:', err);
    }
  },

  bindFilterEvents() {
    const filterMap = [
      { id: 'filter-ano', key: 'ano' },
      { id: 'filter-mes', key: 'mes' },
      { id: 'filter-trafico', key: 'trafico' },
      { id: 'filter-tipo-vuelo', key: 'tipo_vuelo' },
      { id: 'filter-empresa', key: 'empresa' },
      { id: 'filter-ciudad-orig', key: 'ciudad_origen' },
      { id: 'filter-ciudad-dest', key: 'ciudad_destino' },
      { id: 'filter-pais-dest', key: 'pais_destino' }
    ];

    filterMap.forEach(f => {
      const el = document.getElementById(f.id);
      if (el) {
        el.addEventListener('change', (e) => {
          this.currentFilters[f.key] = e.target.value;
          this.refresh();
        });
      }
    });

    const resetBtn = document.getElementById('btn-reset-filters');
    if (resetBtn) {
      resetBtn.addEventListener('click', () => {
        filterMap.forEach(f => {
          const el = document.getElementById(f.id);
          if (el) el.value = 'all';
          this.currentFilters[f.key] = 'all';
        });
        this.refresh();
      });
    }
  },

  getFilterQueryString() {
    const params = new URLSearchParams();
    Object.keys(this.currentFilters).forEach(k => {
      if (this.currentFilters[k] && this.currentFilters[k] !== 'all') {
        params.append(k, this.currentFilters[k]);
      }
    });
    return params.toString();
  },

  async refresh() {
    const qs = this.getFilterQueryString();
    await Promise.all([
      this.updateKPIs(qs),
      this.updateCharts(qs)
    ]);
  },

  async updateKPIs(qs) {
    try {
      const res = await fetch(`/api/kpis?${qs}`);
      const data = await res.json();

      const elPax = document.getElementById('kpi-pax-val');
      if (elPax) elPax.innerText = data.total_pasajeros.toLocaleString();

      const elCarga = document.getElementById('kpi-carga-val');
      if (elCarga) elCarga.innerText = data.total_carga_ton.toLocaleString() + ' Ton';

      const elVuelos = document.getElementById('kpi-vuelos-val');
      if (elVuelos) elVuelos.innerText = data.total_operaciones.toLocaleString();

      const elEmp = document.getElementById('kpi-empresas-val');
      if (elEmp) elEmp.innerText = data.total_empresas.toLocaleString();

      const elRutas = document.getElementById('kpi-rutas-val');
      if (elRutas) elRutas.innerText = data.total_rutas.toLocaleString();

      const elPromPax = document.getElementById('kpi-prom-pax-val');
      if (elPromPax) elPromPax.innerText = data.promedio_pax_vuelo + ' Pax/Vuelo';
    } catch (err) {
      console.error('Error actualizando KPIs:', err);
    }
  },

  async updateCharts(qs) {
    try {
      const res = await fetch(`/api/charts?${qs}`);
      const data = await res.json();

      // 1. Evolución Anual
      if (data.anual && data.anual.length > 0) {
        ChartManager.renderYearlyTrend('chart-yearly', data.anual);
      }

      // 2. Evolución Mensual
      if (data.mensual && data.mensual.length > 0) {
        ChartManager.renderMonthlyTrend('chart-monthly', data.mensual);
      }

      // 3. Top 10 Aerolíneas
      if (data.empresas) {
        ChartManager.renderHorizontalBar(
          'chart-airlines',
          data.empresas.map(e => e.empresa),
          data.empresas.map(e => e.pasajeros),
          'Pasajeros Transportados',
          '#0ea5e9'
        );
      }

      // 4. Distribución Tráfico
      if (data.trafico) {
        ChartManager.renderDonut(
          'chart-traffic',
          data.trafico.map(t => t.nombre),
          data.trafico.map(t => t.pasajeros),
          'Tráfico'
        );
      }

      // 5. Distribución Tipo Vuelo
      if (data.tipo_vuelo) {
        ChartManager.renderDonut(
          'chart-flight-type',
          data.tipo_vuelo.map(v => v.nombre),
          data.tipo_vuelo.map(v => v.pasajeros),
          'Tipo de Vuelo'
        );
      }

      // 6. Top Ciudades Origen
      if (data.ciudades_origen) {
        ChartManager.renderHorizontalBar(
          'chart-cities-orig',
          data.ciudades_origen.map(c => c.ciudad),
          data.ciudades_origen.map(c => c.pasajeros),
          'Pasajeros en Origen',
          '#06b6d4'
        );
      }

      // 7. Top Ciudades Destino
      if (data.ciudades_destino) {
        ChartManager.renderHorizontalBar(
          'chart-cities-dest',
          data.ciudades_destino.map(c => c.ciudad),
          data.ciudades_destino.map(c => c.pasajeros),
          'Pasajeros en Destino',
          '#6366f1'
        );
      }

      // 8. Top Países Destino
      if (data.paises_destino) {
        ChartManager.renderHorizontalBar(
          'chart-countries-dest',
          data.paises_destino.map(p => p.pais),
          data.paises_destino.map(p => p.pasajeros),
          'Pasajeros Destino Internacional',
          '#a855f7'
        );
      }

      // 9. Top Rutas O-D
      const rutasTbody = document.getElementById('table-top-rutas-tbody');
      if (rutasTbody && data.rutas) {
        rutasTbody.innerHTML = data.rutas.map((r, idx) => `
          <tr>
            <td style="font-weight: 700; color: var(--accent-cyan);">#${idx + 1}</td>
            <td><span class="badge badge-info">${r.ruta}</span></td>
            <td>${r.ruta_ciudad}</td>
            <td style="font-weight: 600;">${r.pasajeros.toLocaleString()} Pax</td>
            <td>${r.carga_ton.toLocaleString()} Ton</td>
            <td>${r.vuelos.toLocaleString()} vuelos</td>
          </tr>
        `).join('');
      }
    } catch (err) {
      console.error('Error actualizando gráficos:', err);
    }
  }
};
